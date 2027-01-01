# Pass 766 — Ten-edge marked escape and the exact P16 compact-contact theorem

1 January 2027 UTC. **Open.** [Pass 764](Pass-764.md) moved exact power-contact seeds through P15-free regions. The next power scale can now be used in the marked verifier: if no proper price 16 exists, no actual fourteen-edge path joins two different served marks. Incorporating this additional prohibition closes the full marked-terminal escape profiles required for P16. No radius-six theorem is assumed.

## 1. Exact local marked theorem at the next power scale

Let F be simple and dyadic-free, with marks M of degree at least two and all nonmarks degree at least three. Forbid any simple path of exactly 2,6,14 edges between distinct marks. Let \(Q=(x=p_0,\ldots,p_q)\) be a shortest path from x to M, \(p_q\in M\), with exact levels \(d(p_i,M)=q-i\).

The bottom-up DFS profile proof of Pass 764, with the additional literal fourteen-edge marked-path refusal, proves an escape of k edges from x into **every** adjacent off-Q component for
\[
                       (q,k)=(7,8),(6,9),(5,10).
\]
As there, the vertex degree thresholds, actual ancestor coordinates and exact mark flags are retained. If no escape of k edges exists, an undirected DFS of the off-Q component has depth at most k−1. Every descendant-to-exterior contact is to one of its DFS ancestors or an actual Q label. Child subtree interiors are disjoint with no sibling edges. For each state we recursively enumerate all compatible child families and every actual exterior contact mask including the DFS parent, enforcing sufficient root degree by counting all child/descendant incidences to the actual root coordinate. At the far endpoint a child roster which is empty eliminates that entire adjacent component with a missing escape. The proof does not rely on an ambient order or maximum-degree bound.

The necessary test from Pass 764 for length-two and length-six marked paths is now also applied to length fourteen, literally, on each constructed graph. The ancestor mark-mask prefilter similarly forbids two marked ancestor labels separated by those physical lengths along the ancestor spine. The exact BFS-distance-to-marks checks and physical cycle, rooted escape and duplicate-copy checks are otherwise unchanged.

## 2. Cheap sibling refusals, without a surrogate graph

The profile search also uses two new resource masks before constructing a full sibling union:

* For each private vertex of a child profile, record every unordered pair of exterior spine labels it sees. If another child profile records the same pair, their two distinct actual inward sites form a physical square.
* For each private marked vertex, record every exterior spine label it sees. If two different sibling profiles record a common exterior label here, the two distinct private marks have an actual two-edge path through that label, forbidden.

Thus upon extending a family, an intersection in either same-kind mask refuses that option. Both masks are computed only from private vertices outside the whole spine. They never compare two labels merely because they were assigned the same arbitrary name. Multiple paths with a common physical interior inside one profile do not cause self-refusal; masks are intersected only across separate child profiles. These are necessary consequences of actual paths, so skipping the full graph construction at such an option is equivalent to one of the exact old refusals. All compatible families remain exhaustively explored.

The square check inside each actually constructed graph uses the same pair-of-neighbors observation to avoid repeated adjacency scans. The rest of the graph tests operate on the fully assembled physical graph. The search runs with explicit time, profile, family and incompatible-duplicate guards. None of those was reached during the three successful runs. A guard error is never a proof leaf.

## 3. Verification

| q | k | Root profiles | Compatible root families incl. empty | Exact graph checks | Earlier literal sibling refusals |
|---:|---:|---:|---:|---:|---:|
|7|8|0|1|68,619|20,105|
|6|9|0|1|644,681|212,923|
|5|10|0|1|3,590,378|1,189,272|

Unlike Pass 764's nine-edge q=5 case, here each root profile roster is entirely empty. In particular there is no residual single-component exception requiring extra full-degree analysis at x. The maximum intermediate roster in the ten-edge run has 1,813 profiles at one ancestor flag state; all subsequent counts and state flags are in the raw receipt. The proof enumerates local rooted configurations of bounded DFS height, not increasing ambient graph orders, nor a guessed maximum degree.

[Self-authored exact verifier](check_pass_766.js), [raw receipt](check_pass_766.txt). Replay all three completed runs with \`node check_pass_766.js\`, or specify a pair of arguments k q. The source is the native JS computation with a Node entry point; time guards may need to be extended on slower hardware, and an incomplete run gives no proof. No Lean certificate is claimed.

## 4. Exact P16 proper compact-contact seed

Let U be a full-star region in a dyadic-free graph, S its actual external vertex boundary, and C any component of G[U] containing no P16.

If C has no S contacts, all its stars are full. If its diameter is at least six, a geodesic of at least six edges and the nine-edge full-star escape of Pass 763 (with a private dummy tail if the route is shorter than nine) produce P16. Otherwise a free center of radius at most five exists in C, excluded by Mabel's radius-five theorem. Thus M, the served set of C, is nonempty.

If some site sees two distinct S labels, it has an actual proper price-two path. Otherwise each M-site has unique exterior label and internal degree at least two, while each nonmark is full. A simple path of 2,6 or 14 edges between two different marks supplies, by its actual boundary incidences, a proper exact price 4,8 or16 (if the exterior labels agree instead, it already gives a forbidden physical cycle). We may therefore assume all these marked paths absent, and apply §1.

Suppose some x has distance \(d\ge5\) from M. If d=5, the (5,10) theorem gives a real five-edge shortest path plus ten-edge escape, hence P16 in C. For d=6 use (6,9); for d=7 use (7,8). If d≥8, all C vertices within seven steps of x are nonmarked and retain full degree inside C; use the full-star eight-edge escape of Pass 763 with its shortest marked route. These paths again contain P16. Thus every C-site is within distance four of M.

Identify its actual S labels to one free center, preserving every internal edge and actual contact incidence. No duplicates arise because the multi-served case was handled first, and every other vertex is full. The new center has eccentricity at most five. Mabel's [radius-five theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/outer_short_proof.md) forces a dyadic through this center; opening it gives distinct S-endpoints, since equal endpoints would make an original dyadic. The power price is at most sixteen, as no path has sixteen C-sites. We have proved
\[
                  \boxed{\text{Every P16-free full-star component has a proper price in }\{2,4,8,16\}.}
\]
The proof uses no radius-six result or hard bound on the ambient degree or order.

## 5. Larger path-bank consequence

At a true order minimum let A=2 for the simple equal-price projection charge. For every component of G[U] containing P6 in a P16-free U, select one seed from those four possible prices. By private interiors across components, its count at each power is at most \(2|S|\). Thus if a is the number of such components, \(a\le8s\), s=|S|.

Apply the middle-path-label deletion of Passes 759 and 764 to a longest path of p sites in each such component, \(6\le p\le15\). Delete p−4 middle labels, so \(h=|H|\le11a\le88s\). Components meeting the retained ends are P6-free, by the exact end-label geometry. In a detached off-path component, disjoint paths of sizes p and q join to a longer path whenever \(\lceil(p-1)/2\rceil+\lceil(q-1)/2\rceil+1\ge p\). Thus the residual components are P14-free for all p≤15 (maximal p odd15 or even14; smaller p only strengthens the bound). Untouched P6-free components are harmless. Their full ambient degrees remain, and their external boundary lies in \(S\cup H\).

Use the P14-region charge 15,322,834 established in Pass 764:
\[
                  |U|\le15322834s+15322835h
                      \le\boxed{1363732314s}.
\]
The coefficient is explicitly certified but deliberately very conservative. A general full-star region either pays outward growth or contains a large disjoint P16 bank, by removing a maximal packing and charging its exact boundary as in the previous passes. This extends the geometric-growth obstruction across the 16-site scale; it does not mean such a bank is already a dyadic cycle.

Unrestricted solution, radius-six closure and uniform exponential growth remain open. Native Dot compute only.
