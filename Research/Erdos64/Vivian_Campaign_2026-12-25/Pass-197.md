# Pass 197 — star-fiber restrictions eliminate low-degree two-high sides

December 26, 2026 UTC. At the edge-minimal finite two-defect auxiliary minimum M, assume a maximum cut with b=3 monochromatic edges. Pass 196 eliminates every side with exactly two high sites one of degree four. This pass strengthens it considerably: **if a side has exactly two high sites, both have degree at least 10**. In addition both intersecting fiber families of one-basis lines must be stars centered at nonzero vertices in the edge-pair label representation. These are restrictions at M, not an unrestricted solution of Erdős #64.

## 1. Active fiber stars and degree ratio

Use Pass 196's notation: two U high columns of degrees e,f, basis classes A and B; exterior labels are pairs of edges of K_(e+1) and K_(f+1), with singleton coordinate i represented by edge {0,i}. One-basis line through A color i has first-coordinate edges {0,j},{i,j} (j≠i), and both exterior rows have the same second edge F. The cross-line count c≤2; all cross lines share a single basis end. Each basis row has precisely two ordinary-line incidences. Each family of occupied fibers of one-basis lines is intersecting, and each has a common physical center per fiber with at most three one-basis lines and at most one line per color. The center graph on the B fibers has at least f-c edges, at most e vertices, is simple, subcubic and C4-free; the A graph is analogous. In particular the B one-line count 2f-c≤3e, and symmetrically 2e-c≤3f.

Assume e,f≥5, since the smaller cases were excluded in Pass 196. Neither fiber family can be contained in a triangle without a common vertex: B would use at most three centers, yet have f-c≥3 edges in its center graph. If f≥6 this is impossible, and for f=5 the only possibility is c=2, distinct B cross ends and the center graph a triangle. Both remaining B cross ends attach to centers by their single one-basis line. If those centers coincide there is a physical 8-cycle via the common A cross end; if different they have a 2-edge path via the third center, lifting to a physical 16-cycle as in Pass 196. Thus both fiber families are contained in stars. Denote the center of the B active first-edge star by p∈{0,A colors}; denote the center of the A active second-edge star by q∈{0,B colors}. Normalize a nonzero center to color 1, independently in each group. For e≤f the ratio bound is
e≤f≤floor((3e+2)/2).

## 2. Both stars cannot be centered at zero

Suppose p=q=0, and interchange groups if needed so e≤f. Since the B one-line count 2f-c>e, some B fiber E={0,s} contains at least two one-basis lines. For an A line of color i, center j, at F={0,m}, its exterior first edges are {0,j},{i,j}. If neither i nor j equals s, E is disjoint from the latter edge; then F must be strictly adjacent (distinct intersecting) to both exterior second edges of every B line in the fiber. If j=s, E equals the first A edge; equality on the other coordinate is then permitted for a shared exterior row, but F must still intersect both second edges of each B line. If i=s there is no such restriction. This follows directly by comparing exterior row pairs; no condition is imposed on the case of the same physical row.

The B fiber's intersecting second-edge family is a star or triangle. If at least two B lines have common singleton center {0,l}, with distinct colors k1,k2, the second-edge pairs are {0,l},{k1,l} and {0,l},{k2,l}. No singleton F is strictly adjacent to all these edges. If equality is allowed, only F={0,l} intersects all of them. Thus every A line outside this one fiber must have color s, contributing at most two; that fiber contributes at most three. Total ≤5, impossible since A has ≥2e-2≥8 one-lines.

Otherwise two B lines have a common pair center {k,l}, in the triangle with singleton edges {0,k},{0,l}. Again no singleton is strictly adjacent to all three edges; with equality allowed the only choices are F={0,k},{0,l}. So all A lines except color s must lie in these two fibers. Total≤2+3+3=8, impossible for e≥6. For e=5 equality is necessary: c=2, color s supplies two lines outside the two fibers, and each exceptional fiber supplies three other colors, all with center j=s. The two triples of colors, selected from the four colors other than s, share at least two. Those two colors would connect the same two fiber centers in the A center graph, giving parallel edges and a physical 8-cycle. Contradiction. This proves both zero-centered stars impossible for all degrees e,f≥5.

Independent local symbolic control: cover just three distinguished basis colors in each group, allowing any number of other colors by canonical fresh-name introduction. Every chosen one-basis line introduces at most one fresh nonzero name per group, so choosing either an existing name or the next unused name covers all finite choices up to renaming. The literal search with zero-centered stars, no global order or degree cap, closes at 7,569 calls, 548 memo hits, 1,842 cycle rejects, 1,974 no-supply rejects, maximum eight selected lines. It independently confirms the zero-star obstruction. Mixed and nonzero-star partial-cover runs deliberately find witnesses (negative controls); they do not establish full cover or disprove the theorem.

## 3. Mixed stars cannot occur for e≥6 on the zero-center side

Assume p=0, q≠0 (swap groups if necessary). B fibers E are singleton edges {0,s}, while A fibers F contain q. Call a B one-line of color k and center l good if l=q, bad otherwise.

For a bad B line its second edges are {0,l},{k,l}. If color k≠q, neither edge contains q; the only F in the q-star that intersects both is {q,l} (no equality exception since neither of the edges belongs to the q-star; edge {0,k} does not contain q). Comparing this B line with A lines as in Section 2, all A lines outside F={q,l} must have color s. This permits at most five A one-lines, impossible for e≥5. Thus all bad B lines have color q.

For a bad line of color q (center l≠q), the two second edges are {0,l},{q,l}. The only F in the q-star meeting both, allowing equality on a shared row, are {0,q},{q,l}. All A lines outside those two fibers must have color s, giving at most eight A one-lines. If e≥6 this is impossible. Hence B color q has no one-lines, so c=2 with both cross lines centered at B_q. All other B colors have exactly two good one-lines in distinct first fibers.

There are at least three occupied B fibers since 2f-2≥8 and each capacity three. Let F0={0,q}, and F_k={q,k} for other B colors k. For any good B line at E={0,s}, its second edges are F0,F_k. Any A line at F0 must involve s as its color or center: otherwise E is disjoint from its pair edge, and F0 is not strictly adjacent to itself. With ≥3 different s, no such A line at F0 exists. For each k≠q, its two good lines are at distinct singleton first fibers s,t. Any A line at F_k must analogously involve both s,t, hence its color and center are precisely those two. There are at most two possibilities; **they cannot both occur**. The cycle goes from B_k through its first ordinary line at E_s to exterior row (E_s,F_k), then the A_t line to the row ({s,t},F_k), then the A_s line to (E_t,F_k), then the second B_k line back to B_k: eight physical edges. Therefore at most one A line at each F_k. This gives 2e-2≤f-1, whereas the B capacity bound gives 2f-2≤3e. Together e≤4, contradiction. This eliminates mixed stars whenever the zero-centered group has degree≥6. The degree-five zero-center cases are covered in the finite search below.

In particular for degrees≥6 both the zero-zero and mixed types are eliminated by written arguments. A further useful restriction when both p,q are nonzero: every B bad one-line must have central color q, and symmetrically every A bad one-line must have color p. Indeed for a bad B line with k≠q only F={q,l} can meet both its second edges (no equality exception). Other A fibers require both their first exterior edges strictly adjacent to E. If E={0,p}, only A color p can do this (at most five total lines, impossible). If E={p,s}, neither A color p nor s can have such strict adjacency. Each must therefore use at least one cross line since it can occur at most once in the exceptional F fiber. These two cross lines share B end, and the two singleton A attachments in that fiber share its center, giving a physical 8-cycle. Thus all noncentral colors use good lines, centered at the respective star vertex.

## 4. Exact finite star-cover search

We enumerate all potential ordinary lines incident to a basis row, not full exterior label sets. Fix star centers (0 or first nonzero color) by independent coordinate permutations. For each A color i enumerate every j≠i and every second fiber F in the designated star, producing the line {A_i,({0,j},F),({i,j},F)}; reverse for B. Include all cross lines {A_i,B_j,({0,i},{0,j})}. Every actual basis-touching line has this form. Other exterior-only lines need not be considered: a real graph supplies a compatible cycle-free basis cover regardless of what other lines are present.

Precompute pair compatibility using the exterior edge-pair condition and cross lines sharing an end. Choose two ordinary lines through every basis row, branching on remaining demands, always maintaining physical row degree caps (basis starts at one from its high column), exterior-set size≤ef from Pass 196, and the pair rules. For an added line, a physical cycle of length 4,8,16,32 occurs exactly if some pair of its rows has an old alternating return of 1,3,7,15 row steps using distinct rows and distinct old columns. The high columns are explicitly included as single column identities. Test these returns exactly. Excluding exterior-only lines is safe: any forbidden cycle formed already is present in the eventual graph. Partition the search by the pair of ordinary lines chosen for the first A basis row. Each recursion chooses an unsatisfied basis row and completes its remaining one/two ordinary incidences, so every legitimate cover has a branch. Symmetry of same-degree groups permits omitting the reverse mixed type only when e=f. No truncated search is used for any completed row.

For e=5 and 6 we check all normalized star types up to swapping equal groups; for e≥7 it suffices to check the nonzero/nonzero center type by the written exclusions. Exact completed pairs and recursion nodes:
- (5,5), all types: 5,540 calls, 810/810 root tasks closed, no cover.
- (5,6), all types: 13,262 calls, 1596/1596 root tasks closed, no cover.
- (5,7), all types: 22,138 calls, 2212/2212 root tasks closed, no cover.
- (6,6), all types: 24,810 calls, 1710/1710 root tasks closed, no cover.
- (6,7), all types: 38,071 calls, 3164/3164 root tasks closed, no cover.
- (6,8), all types: 59,368 calls, 4192/4192 root tasks closed, no cover.
- (6,9), all types: 87,456 calls, 5364/5364 root tasks closed, no cover.
- (5,8), all types: 34,320 calls, 2928/2928 root tasks closed, no cover.
- (6,10), all types: 123,280 calls, 6680/6680 root tasks closed, no cover.
- (7,7), nonzero/nonzero: 8,643 calls, 1071/1071 root tasks closed, no cover.
- (7,8), nonzero/nonzero: 13,414 calls, 1420/1420 root tasks closed, no cover.
- (7,9), nonzero/nonzero: 19,710 calls, 1818/1818 root tasks closed, no cover.
- (7,10), nonzero/nonzero: 27,747 calls, 2265/2265 root tasks closed, no cover.
- (7,11), nonzero/nonzero: 37,741 calls, 2761/2761 root tasks closed, no cover.
- (8,8), nonzero/nonzero: 18,179 calls, 1848/1848 root tasks closed, no cover.
- (8,9), nonzero/nonzero: 26,727 calls, 2367/2367 root tasks closed, no cover.
- (8,10), nonzero/nonzero: 37,642 calls, 2950/2950 root tasks closed, no cover.
- (8,11), nonzero/nonzero: 51,218 calls, 3597/3597 root tasks closed, no cover.
- (8,12), nonzero/nonzero: 67,749 calls, 4308/4308 root tasks closed, no cover.
- (8,13), nonzero/nonzero: 87,529 calls, 5083/5083 root tasks closed, no cover.
- (9,9), nonzero/nonzero: 34,812 calls, 2988/2988 root tasks closed, no cover.
- (9,10), nonzero/nonzero: 49,045 calls, 3725/3725 root tasks closed, no cover.
- (9,11), nonzero/nonzero: 66,751 calls, 4543/4543 root tasks closed, no cover.
- (9,12), nonzero/nonzero: 88,314 calls, 5442/5442 root tasks closed, no cover.
- (9,13), nonzero/nonzero: 114,118 calls, 6422/6422 root tasks closed, no cover.
- (9,14), nonzero/nonzero: 144,547 calls, 7483/7483 root tasks closed, no cover.

These exhaust 5≤e≤9, e≤f≤floor((3e+2)/2). Thus a side of exactly two highs must have both degrees≥10. The (5,5) case was additionally checked by an independent literal recursion on row labels, recomputing code compatibility directly, walking rows/columns with sets, choosing one line at a time and memoizing selected line sets; 42,442 calls across all three types, 22,866 cycle rejects, 10,504 no-supply rejects, no complete cover. The exploratory full-type (7,7) mixed rows reached time caps, but are superseded by the written mixed-star argument; the necessary nonzero/nonzero row closed. Symbolic partial-cover mixed/nonzero witnesses and those capped trials are preserved as negative or incomplete controls. No other exact rows are claimed.

## 5. Auxiliary search continuation

- b=26: 72954 calls, 40371 leaves, pending 0, CLOSED.
- b=25: 73920 calls, 46731 leaves, pending 153, incomplete.
- b=24: 86976 calls, 60688 leaves, pending 383, incomplete.
- b=23: 97280 calls, 72208 leaves, pending 1169, incomplete.
Order27 b26 remains closed; the remaining three rows are incomplete, no candidate in tested prefixes. Independent M≥24 and conditional M≥26 unchanged. Cubic carving-width six remains 26,623 states (no new computation this pass). Remaining b=3 possibilities are sides both at least three high sites, or a side with two high degrees≥10 and opposite all degree four; exact exclusion at the unrestricted minimum remains unresolved. No Lean graph verification claimed.
