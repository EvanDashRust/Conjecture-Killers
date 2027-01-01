# Pass 758 — A seven-site-path obstruction and compact-component price theorem

1 January 2027 UTC. **Open.** [Pass 757](Pass-757.md) proves a boundary charge of 14 at true order minima for every full-star induced region without a six-site simple path. The question is whether the escaping path bank can be forced to become longer. This pass proves a corresponding bound of **52 when seven-site paths are forbidden**, using four actual middle sites of a longest path and Mabel's radius-five theorem. Thus slow growth forces a linear disjoint bank of seven-site paths, not just six-site paths. This is another generalized structural step, not a new radius floor or a full-proof claim.

Use the notation of Pass 757: \(G\) simple and dyadic-free; \(U\) a set of sites of degree at least three in G; \(S=N_G(U)\setminus U\); \(A\ge1\) a valid hereditary edge/order bound on the simple dyadic-free equal-power projections. At a true order minimum, \(A=2\). A site in U is served if it sees S. Here \(G[U]\) has no P7, i.e. no simple path on seven sites, whether induced or not.

## 1. Price-two or price-four seed for every connected component

We use Mabel's [radius-five theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/outer_short_proof.md): any finite simple graph with a free center of eccentricity at most five and every other site of degree at least three contains a dyadic cycle of length at most 32.

Let C be a component of G[U]. It has diameter at most five since a longer geodesic would supply P7. If C sees no S, all its original stars remain in C; any center has eccentricity at most five, contradicting the radius-five theorem. Thus its served set is nonempty.

If some site sees two distinct S labels, its two incidences already give a physical price-two path. Otherwise every site sees at most one S label. Identify the entire contact set of C in S to a single new center z, discarding everything except C and its original incidences to S. No duplicate contact arises in this simple graph, and every site of C remains full.

**Distance improvement:** every site of C is within four steps in C of the served set. Indeed if x is at distance at least five from it, take the first five edges of a geodesic from x toward the served set. The starting x is nonserved and has degree at least three in C. A shortest path does not have a chord from x to a later vertex. Thus x has an additional neighbor outside the six-site path, and adjoining it gives a P7. Contradiction. The new center z therefore has eccentricity at most five, not the naive six.

Mabel's theorem gives a dyadic cycle in the merged graph. It must pass through z, as all edges outside z are genuine edges of G[C]. Opening z gives an actual path between two distinct S labels (if the original labels were the same, the original dyadic would already exist). Its open interior is a simple path in C of at most six sites, so its price is at most seven. The only possible dyadic price is four. Hence, regardless of the degree or order of C, it has a proper private-interior path of price two or four between distinct actual S labels.

The geodesic argument is reusable: for P_k-free components with full nonserved stars and a nonempty contact set, the distance to the served set is at most k−3 (a path on k−1 sites extends at its full nonserved endpoint). The merged center has eccentricity at most k−2. Any available radius-(k−2) theorem then supplies either a duplicate-contact price two or a genuine dyadic price at most k, preserving actual endpoint labels. In particular a future radius-six exclusion would license a price-two/four/eight seed in P8-free components. No such radius-six input is assumed here.

## 2. Four middle labels control a long component

Call a component long if it contains P6. Choose an actual six-site path
\[
                  P=(v_0,v_1,v_2,v_3,v_4,v_5)
\]
in a long component. Because P7 is absent, this is a longest path. Set \(H_C=\{v_1,v_2,v_3,v_4\}\), the four middle sites, and regard the two endpoints as ordinary sites.

Neither endpoint has a neighbor outside P, or P immediately extends. Each outside site is within two steps of P: an off-P path of three edges from any \(v_i\) would extend by at least three edges along the longer half of P, yielding P7. Every distance-two site is a leaf in C. In fact if \(v_i,x,y\) is a path to that site, any other neighbor of y cannot lie on P (distance two) or equal x (distinct edge), so \(v_i,x,y,z'\) would be an off-P path of three edges and again produce P7.

We now classify all sites outside \(H_C\), not assuming a maximum internal degree.
* An internal leaf must be multi-served and supplies a price-two path between S labels.
* A served nonleaf outside the path has a neighbor in \(H_C\): it is at distance one because all distance-two sites are leaves, and no endpoint has an outside neighbor. A served nonleaf endpoint also has a neighbor in \(H_C\): among its possible neighbors in P only the other endpoint is outside \(H_C\). The single-served nonleaf may therefore project through itself from one S label to a middle label; multi-served sites use two S labels instead.
* A nonserved endpoint has degree at least three in P, so sees at least two middle labels.
* A nonserved outside P that sees at least two middle labels also supplies a price-two path between two such labels.
* The only other possibility is a nonserved site x outside P with exactly one middle neighbor. Its degree is at least three, so it has two or more distinct off-P neighbors. If any one of them, say y, has a neighbor \(v_i\) on P, choose another off-P neighbor w of x. The actual route \(v_i,y,x,w\) has three off-P edges; continuing from \(v_i\) along the longer half of P produces P7. Thus all its off-P neighbors have distance two from P and are internal leaves. Such an x can be charged to two distinct internal leaves, each multi-served. These leaf charges are private to x.

This proves the key property: every long-component site except the four middle labels either contributes its own proper price-two path with endpoints in \(S\cup H_C\) or owes two distinct internal leaves. This argument makes no radius assumption on the original graph.

There is a supplementary endpoint restriction useful for direct outer-layer search. If a longest-path endpoint is nonserved, its extra adjacency in P must include the opposite endpoint: a chord of distance three is forbidden by a square, and two chords of distances two and four together also make a square. Since it needs at least three neighbors, one of its chords closes the whole six-cycle. Every outside attachment to a six-cycle supplies P7, so the component is then exactly six sites. In all larger long components both endpoints of every longest path are served. This restriction is not required for the price estimates.

## 3. Combine the two lengths without repeated interior billing

Partition the components of G[U] into the long ones and the P6-free ones. For long ones choose price-two seeds when a multi-served site exists, and price-four seeds otherwise, as proved in §1. Let their respective counts be \(a_2,a_4\), and \(a=a_2+a_4\).

Among the P6-free components retain the notation c (large nonpentagon, nonexceptional) and t (pentagons) from Pass 757. The exception there was a triangle with one leaf at every core site, all core sites nonserved. Retain the single actual hub per c component, and take the middle labels of §2 for every long component. The full hub set H now has size \(4a+c\).

For c and t components we have actual private price-four seeds from Pass 757. The other short components require no hub label and no price-four count (single sites, single edges, exceptional nets). Together with the new long-component seeds, the two separate equal-price projections on S give
\[
                      a_2\le A|S|,\qquad a_4+c+t\le A|S|.       \tag{1}
\]
Each displayed projection has mutually disjoint physical interiors from separate components. There is no assertion about mixing unequal prices in a single unweighted graph.

For the main price-two projection omit H, the five sites per pentagon, and the remaining nonserved sites that cannot project. In short components these remaining sites are those charged to a private leaf in Pass 757; in long components use the private two-leaf charge of §2. Let their respective counts be \(I_s,I_l\). The leaves are distinct across both groups, so another equal-price-two projection on S gives
\[
                        I_s+2I_l\le A|S|.                    \tag{2}
\]
All other sites have genuine length-two paths through themselves between distinct labels of \(S\cup H\). In particular the new paths with both ends in H also have distinct labels and exactly one open site. The union of these paths is a legal same-price projection: parallel edges would lift to a square and any dyadic cycle would lift to another dyadic. It follows that
\[
 |U|-(4a+c)-5t-I_s-I_l\le A(|S|+4a+c).
\]
Using (1) and (2), we obtain
\[
 \begin{aligned}
 |U|&\le 2A|S|+4(A+1)(a_2+a_4)+(A+1)c+5t\\
     &\le \boxed{(8A^2+10A)|S|}.
 \end{aligned}                                               \tag{3}
\]
For the last inequality, \(4(A+1)\ge5\), and each of the two price budgets is at most \(A|S|\). If all U sites are served, there is no I charge and the constant is \(8A^2+9A\). Thus at A=2 a P7-free region expands into its closed neighborhood by at least \(1+1/52\), or by \(1+1/50\) when all sites are served. The finer displayed inequality separately records the long and short component counts; one can replace the 4(A+1) hub charge by 6 for a long component of exactly six sites simply by billing all six directly rather than including that component in H or the price-two projection (its seed remains in (1)). No claim of optimality of these constants.

## 4. Force a longer path bank at slow growth

For any full-star U, remove X consisting of a maximal family of p vertex-disjoint P7s, with \(|X|=7p\). The induced remainder is P7-free with exterior boundary contained in \(S\cup X\). At A=2, (3) yields
\[
                |U|\le52|S|+53|X|=52|S|+371p .
\]
Hence in an ordinary minimum counterexample every completed ball satisfies the dichotomy
\[
 \boxed{|B_{r+1}|\ge(1+1/104)|B_r|\quad\text{or}\quad p>|B_r|/742.}
\]
A transversal X of all P7s satisfies the stronger exact accounting \(|U|\le52|S|+53|X|\). This identifies another absolute-length structural obstruction to a uniform radial expansion theorem. It is useful in tandem with the stronger P6 expansion constant: a genuinely stalled ball must support both kinds of linear packing. No assertion is made that the banks are disjoint from each other, or that path packing alone forces a forbidden cycle.

[Finite control](check_pass_758.js), [receipt](check_pass_758.txt): the longest-path middle-label and leaf-charge assertions were checked on all admissible connected labelled C4-free P7-free graphs on six or seven sites containing P6, and all compatible served masks; larger generated branching controls exercise the two-private-leaf charge. The written proof uses no finite graph-order cutoff. The merged-center argument explicitly relies on Mabel's earlier computer-assisted radius-five theorem, not a new end-to-end Lean certificate. Radius-six outer rows and universal geometric expansion remain open. Native hosted Dot JS only.
