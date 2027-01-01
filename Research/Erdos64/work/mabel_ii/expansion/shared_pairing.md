# Every even selection at a star can be paired in private physical returns

1 January 2027 UTC. This is an exact packing consequence of **order minimality**, independent of expansion, girth, or numerical cutoff. It complements [multiple cycle choices at a single center](../../astra63/hub_cycle_families.md) and the [cut length bound](shared_cut_returns.md). There is no assumption on the degrees of the other vertices.

## 1. One center

Let G be an ordinary order-minimum counterexample, or a [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction). The edge tie-break is unnecessary. Fix **any** vertex y and **any** selection T of its incident edges.

* If \(G-y\) is connected, all the selected edges except possibly one when \(|T|\) is odd can be paired. In particular when \(|T|\) is odd one can prescribe which edge remains unmatched by omitting it in advance.
* Without that connectivity assumption, leave one edge in each component of \(G-y\) with an odd number of selected edges. Any one such edge per odd component can be prescribed.

Each pair belongs to one actual simple cycle, using exactly the two paired edges at y. The cycles in this family are vertex-disjoint **except at y**. For a selection paired in full every chosen edge belongs to its indicated cycle. Each cycle may contain neighbors whose spokes were not selected. No pairing of the selected edges is prescribed, and their cycles together are not one simple cycle.

For example the entire star at every even-degree site is so covered at either minimum. In the [ordinary cutvertex case](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex), the degree is four and the two lobes each use two incidences. This conclusion uses no auxiliary minimum to handle the non-cutvertex case.

## 2. The general matching formula

Use any finite graph G and a set H of vertices. Take T to be any selection of edges crossing from H to \(F=G-H\), with \(m=|T|\). An ordinary site x of F carries \(r_x\) distinct tokens, one per selected incidence from x to H. They retain their original labels in H. A pairing consists of vertex-disjoint paths in F, each joining the two feet of paired tokens. Two different tokens at one foot can be paired by the trivial path there. Paths may go through feet of unused tokens. Appending the two actual incidences gives a simple physical path between different labels or a simple cycle if the two labels agree. The latter has different feet by simplicity. The only allowable shared vertices are the labels in H.

For \(S\subseteq V(F)\) put \(r(S)=\sum_{x\in S}r_x\) and let \(o(S)\) count components W of \(F-S\) with \(r(W)\) odd. The minimum number D of unused tokens is
\[
        \boxed{D=\max_{S\subseteq V(F)}(r(S)+o(S)-2|S|).}       \tag{1}
\]
This formula permits repeated tokens at a foot, which is important when H has several labels.

To verify it, make two adjacent twins for each site of F, use all four edges on the twins for each F-edge, and join each token vertex to both twins of its own foot only. Pairing k paths gives a matching of size \(|F|+k\) by using the two twins at each traversed site for the two successive edges, matching unused pairs of twins together. Conversely compare a matching of this size with the matching of all twin pairs. Their symmetric difference contains at least k augmenting paths for the latter. These begin and end at tokens and alternate across the matched twin pairs, hence give disjoint genuine paths on ordinary sites, each site used at most once even across the whole family.

Apply the [Tutte–Berge formula](https://www.cs.mcgill.ca/~ytamit/files/proof-tutte-berge.pdf#page=1) on this matching graph, as in [the physical projection test](../../astra63/projection_parity.md). The matching deficiency is D and equals the maximum number of odd components after a vertex deletion minus the size of the deletion. One may restore any singly deleted twin or any deleted token without reducing this difference. A singly deleted twin sees just one existing component through its surviving twin. A token sees at most one since the twins are adjacent. Thus each restoration decreases the odd count by at most one. With just whole twin pairs deleted, those for S, the isolated token vertices number \(r(S)\). Every remaining component has parity given by its token count. This proves (1).

Among maximizing S choose one of least size. For every \(x\in S\) we have
\[
              r_x+\#\{\text{odd components adjacent to x}\}\ge4. \tag{2}
\]
Indeed call the left side j. Restoring x changes the right side of (1) by \(2-j+(j\bmod2)\), which must be strictly negative. Thus every site x of S has degree at least four in G. Moreover after deleting **any one whole component** of \(F-S\), every such x still has at least three incidences, using selected edges to H and at least one edge per other odd neighbor component. Contacts to different components and the tokens are counted at distinct neighbors.

## 3. Applying minimality at one label

Set \(H=\{y\}\). Suppose S is nonempty. By (2) there exists an odd component, and \(r(S)+o(S)\ge4\). Delete any one odd component from G. Every surviving vertex of S is full by (2). At y, count the selected edges to S and one to each remaining odd component. At least three edges survive. All other surviving sites retain their entire original stars, including a possible lone original defect.

The surviving graph is nonempty and strictly smaller. It contradicts ordinary minimality in the unrestricted case and one-defect minimality in the one-defect case. These are induced-subgraph comparisons at the respective minima. Hence S is empty and \(D=o(\varnothing)\). Omitting any prescribed one selected edge per odd component first leaves the same proof with even counts. This proves §1.

For the full star in a 2-connected host, a selection of at least \(\alpha n\) spokes gives, simultaneously, at least \((\alpha n-1)/2\) cycles of this kind. Their lengths sum to at most \(n-1+\lfloor\deg(y)/2\rfloor\). More strongly their length moment of some fixed exponent \(1+\eta>1\) is \(O(n)\) by [the physical path moment](../../astra63/uniform_path_moment.md#1-theorem) on the disjoint open paths in G. The separate [short-return ordering](shared_turns.md) obtains an exponent greater than two at degrees at least five with edge congestion two and no assertion of vertex disjointness.

## 4. Several high receivers

Now use the edge tie-break and take H consisting of vertices of degree at least five. The conclusions below hold at both minima. At a minimizing S in (1), every member is high by (2). High sites are independent, so \(r(S)=0\). If \(F-S\) is empty then \(D=0\) by (1). Otherwise **every** component W of \(F-S\) requires a label in H with at least \(\deg_G(y)-2\) true neighbors in W. Indeed if all H labels stayed full on removing W, then all S vertices would too by (2), and the same deletion comparison as in §3 applies. A label of degree at least five cannot pay two different W. Thus for \(h=|H|\ge1\)
\[
                \#\{\text{components of }F-S\}\le h,\qquad
                         D\le h-2|S|\le h.                       \tag{3}
\]
This charges labels by actual degree loss in G even when only a few of their edges were selected as T. When \(h\le3\) the maximizing S is empty by (2). For H allowed to include degree-four sites the same proof charges those sites up to twice and gives \(D\le h+\#\{y\in H:\deg_G(y)=4\}\). Applied with S empty, the component payment itself needs no tie-break. It proves that an arbitrary deletion of high sites has at most the same number of components as this label budget.

In particular, if \(o(n)\) high labels carry \(\alpha n\) genuine incidences, **all but \(o(n)\)** of those incidences can be paired using pairwise vertex-disjoint ordinary interiors. In a 2-connected host the same \(1+\eta\) length moment holds across the entire selection. At an ordinary cutvertex split any path visiting that site into at most two lobe subpaths, using the two 2-connected one-defect minima and charging this one extra split by convexity. Unlike §1, the paired labels in §4 can differ. This theorem offers no permission to identify them to turn an open path into a cycle.

## 5. Any cut, including weak sides well below the minimum

For a simple dyadic-free graph G of order \(g\le n\), let d be its number of sites below degree three, and put \(\epsilon=1\) when \(g=n\) and \(d=0\), zero otherwise. A degeneracy ordering has at most two later neighbors at every site, with a possible third at the first site in the case \(\epsilon=1\). Indeed for smaller graphs 2-degeneracy follows by ordinary minimality. At equality first remove a site of degree at most three, or at most two when possible. Such a site exists since otherwise any one deletion keeps a full nonempty graph.

For any H and any T in §2, writing \(e(H)\) for the internal edge count, one has
\[
                    \boxed{ D\le 2|H|-e(H)+d+\epsilon .}        \tag{4}
\]
In fact for any S, the earliest site of every component of \(G-(H\cup S)\) has an earlier neighbor in \(H\cup S\) unless originally low or the possible exceptional first site. Charge one outgoing edge there. Edges internal to \(H\cup S\) have already spent another \(e(H)+e(S)+e(H,S)\) outgoing incidences. The one extra unit \(\epsilon\) can be needed either inside this set or outside it, never both. Thus
\[
         o(S)\le 2(|H|+|S|)+d+\epsilon-e(H)-e(S)-e(H,S).
\]
Use \(r(S)\le e(H,S)\) in (1), proving (4). In particular for a region U with actual boundary B and full stars inside \(G[U\cup B]\), all but \(O(|B|+d+1)\) of its true incidences into B can be paired with private ordinary parts lying in U. The graph for this application is the closed region, with the boundary marked as possible low sites. There is no hypothesis of small boundary degrees or connected U.

This is a packing of true simultaneous passages. Pairing the incidences does not choose their individual lengths or turn their summed cost into one circumference.

## 6. One subcubic forest works for all selections on a cut

Here is a constructive variant of (4). Keep the same ordering and orient each edge towards its later endpoint. For each \(x\notin H\) with at least one incoming edge from another site off H, select one such incoming edge. The selected edges form a forest. Indeed on an undirected cycle the latest vertex would have two selected predecessors. Every tree has one root, which has no incoming edge off H. Write r for the number of roots and l for the number of **all** edges oriented from H to its exterior. Then
\[
       r\le d+\epsilon_{\rm out}+l,\qquad
       l\le2|H|-e(H)+\epsilon_{\rm in},
          \qquad\epsilon_{\rm out}+\epsilon_{\rm in}=\epsilon ,
\]
allocating the possible initial exception according to its membership in H. Every other full site has an incoming edge and so a root of that kind requires a distinct edge leaving H.

Append one leaf token at its ordinary foot for **every** cut edge directed to H. If all the feet of the oppositely directed edges also have degree at most three in G, append those leaf tokens too. The result is subcubic. In the first case at most one parent and at most two later incidences occur, with a possible third later incidence only at the initial root. In the second case each newly appended incidence simply uses an otherwise unused physical edge at a site of degree at most three. Thus all tokens can be used at a set of high labels under the edge tie-break.

Any even selection of leaf tokens **within each tree** pairs there by vertex-disjoint paths: retain each edge cutting off an odd number of selected leaves on either side. Every nonterminal then has even degree at most two, and there is no cycle. Restoring just the two boundary ends of each path gives the physical passages of §2. The one fixed forest works for all such parity choices. In the general case one can also pair a token of an omitted edge at a root hit by that edge. Namely at each nonexceptional full root without incoming ordinary edges, append one of its incoming label edges as a leaf. There is room since the root has no parent. This pays at least \(r-d-\epsilon_{\rm out}\) of the l omitted tokens. Leaving at most one unpaired selected token in each tree in addition to the still omitted ones proves (4) directly.

At the **one-defect order minimum** the single-star result has a uniform form. For any y there is a single subcubic tree on \(G-y\) with the y incidences represented by leaves, simultaneously supporting all even choices of spokes. To see this place the sole bivalent first, if it exists and differs from y. Otherwise choose an initial site of degree at most three other than y. Such a site exists since deleting y cannot leave a smaller full graph. Continue the degree-at-most-two removal order keeping y to the very end. This is possible because any graph strictly below N on at least two sites has **at least two** vertices of degree at most two. If it had just one, a possible isolate or leaf could be deleted, leaving a nonempty graph of minimum degree two with at most one bivalent. The other cases already contradict N. Every site other than the two prescribed extremes in the order has original degree at least three, hence an earlier ordinary neighbor. Therefore the forest on the ordinary sites has only its first root, and every y edge was directed to y. This use of the strict guard after the first deletion need not hold when the ordinary minimum is larger than N.

### Uniformity at the ordinary minimum, including larger order than N

There is a simpler extension proving the same fixed-tree conclusion also in **every 2-connected ordinary minimum**, with no edge tie-break. Take y of degree at least three. In the connected \(G-y\) take a tree of minimum order containing at least three neighbors of y. It has exactly three such neighbors since a leaf must be one and deletion of that leaf would still leave three if there had been more. Every leaf is one of these three, so the maximum tree degree is three. No y neighbor in the tree has degree three in it, since all three branches at such a site would need a different y neighbor.

Now grow the tree, never exceeding degree three **including one reserved incidence at each neighbor of y**. If it omits an ordinary site and no growth by one actual edge is possible, every site seeing an omitted vertex has three incidences inside the tree plus its reserved spokes, counted together. A site seeing no omission has its entire original star in the graph induced by the current tree vertices and y. Since y already has three neighbors there, this is a smaller full counterexample. Thus growth reaches all sites. Replacing the reserved spokes by their individual leaf tokens gives the required subcubic tree. This argument uses the ordinary comparison at its own order and never assumes that an arbitrary proper subgraph lies below N.

More generally **any** initial tree satisfying these degree caps and containing three y neighbors extends this way. At the edge-minimized ordinary order, if y is high, all neighbors of y have degree at most two in \(G-y\), so a minimal tree connecting any prescribed three neighbors qualifies. The same growth test applies at the one-defect minimum with an original low site retained as the permitted exception, or starting with the two neighbors when y is the bivalent. In the cutvertex case use the two separate trees of the two lobes.

In particular one may prescribe any simple cycle through y as an available individual pair path. Start with that cycle opened off y. If y has degree at least three in the 2-connected host and the open path contains just two neighbors of y, bring a third by a path in \(G-y\) stopped at the first hit on the open cycle, choosing a shortest such path. The hit at either endpoint has room and a hit in the interior is unmarked, hence also has room. All path interiors have degree at most two. This keeps the prescribed open path in the eventual tree. It does not force that pair to occur in a larger simultaneous choice.

## 7. Arbitrarily many incidences on one small physical tree

At either edge-minimized order minimum take H high, and let m be its total number of incidences. The forest of §6 has all m tokens and at most \(r\le2|H|+2\) components. Fix an integer \(k\ge2\). Root each nontrivial tree at a degree-two site inserted temporarily on any edge. Take a deepest subtree with at least k token leaves, remove it and repeat. Each removed subtree has between k and \(2k-2\) tokens since each child had fewer than k. The harmless temporary root can be suppressed again. At most \((k-1)r\) tokens remain uncovered. All the connecting subtrees are disjoint on ordinary sites.

If \(m\ge\alpha g\) and \((k-1)r\le m/2\), this gives at least \(\alpha g/(4k)\) disjoint trees, and at least \(\alpha g/(8k)\) of them use at most \(8k/\alpha\) ordinary sites. In particular with just one large center y all pairs of distinct token leaves of one tree give actual simple cycles through y, in an order-linear support bound for **any k** up to the indicated quota. For a simultaneous selection take just a disjoint pairing as in §6. A union traversing y several times is still not one simple cycle.

## 8. A second family leaving the selected cycles

At either minimum use the whole star of y, omitting one specified spoke if the degree is odd. Write \(2k\) for the selected count and take a pairing from §1 minimizing the total length of the k cycles. Let D be their union of vertices, of which L lie off y. The base cycles use \(L+k\) edges. Write a for the number of other actual edges of \(G[D]\), and take a largest packing of p pairs in §2 for all the edges from D to its complement, with H there equal to D. Then
\[
                         a+2p\ \ge\ k-4.                        \tag{5}
\]
Indeed the degree sum at the vertices of D is at least \(3L-1+2k\), allowing one old bivalent. Thus there are at least \(L-1-2a\) cut edges. The bound (4) here is \(2(L+1)-(L+k+a)+1=L-k-a+3\). Subtraction proves (5). This argument does not suppose the complement connected.

The a additional edges are direct passages and the p additional returns have pairwise disjoint ordinary interiors **off all the original cycles**. Endpoints may repeat. Each direct passage missing y joins different cycles, since a chord of one open path would shorten the selected pairing. Any return with two different endpoints in one open path has length at least the distance on that path, by the same comparison. A return with different endpoints on two different open paths, or a direct edge of that kind, gives one genuine simple cycle through y with two independently selected legs. At either end there are two arcs to y on the corresponding old cycle. The two old cycles share just y and the return avoids both internally. The two available lengths at an end may coincide. This establishes a supply of further contacts without asserting that all contacts pass between different cycles or that several turns through y can be combined.

[Finite controls](shared_pairing_check.py) and [receipt](shared_pairing_check.txt) compare direct packing of genuine simple paths, twin matchings and the exact odd-component formula on 4,688 tests. The fixed-tree construction also passes 528 even selections. The positive minimality fixtures test the corresponding hereditary degree assumptions, with no dyadic-free claim. A 2-connected fixture with independent high sites and no edge deletion preserving the degree condition still misses two of four spokes when the order test is dropped. A five-vertex wheel shows why prescribing the individual pairs is different. Run `python -B shared_pairing_check.py` here.
