# A layer of expensive links forces a real star or a two-label family

2 January 2027 UTC. This uses the [component and repeated-entrance tests](radial_relative_volume.md#2-blocks-across-many-components) and the price of an **arbitrary path** at a single rigid opening. The occurrence count has an exponent proportional to \(p/t\). At a bounded price ratio, a superpolynomial number of links cannot be explained by a high topological fan alone. There must be a large actual star of expensive slots or a second configuration in which the **same two real labels** occur and every part is expensive in both directions.

## 1. Data and statement

Take a [strict ordinary body](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) with maximum through price p at a rigid opening T. Write e for its incoming marker, G for \(T-e\), and \(p_f\) for each real slot maximum. Work entirely within this body, which is simple, dyadic-free and of order strictly below N. The two marker ends are its only possible low sites. Write
\[
                m_t=\#\{f:p_f\ge t\},\qquad 2\le t\le p.
\]
Call such links marked in this proof. Define a witness at threshold t of either type below. Count its size by its number of different gates.

1. There is a common vertex y and a family of different gates \(v_i\) with \(yv_i\) marked. Use the corresponding whole slots. The gates belong to one nonbridge block D in \(G-y\).
2. There are two different common vertices \(y,z\), and a nonbridge block D in a subgraph of G disjoint from them. There are different gates \(v_i\) in D. Each has a connected open part \(U_i\) of T, with exactly \(v_i,y,z\) as outside neighbors. It misses D and the marker ends. Each of y,z has **one** logical edge into \(U_i\), and \(v_i\) has two neighbors outside \(U_i\) in D. The parts are disjoint and nonadjacent. Include the real slots on all edges meeting \(U_i\), with no contact-to-contact edge. On each such part identifying y,z gives a simple dyadic-free graph of strict order, with a **single physical** incidence into each actual label and at most two at the gate. There is an individual marked link meeting \(U_i\) that can be used at its maximum on a proper path from \(v_i\) to **either** label, avoiding the other, within that part.

Take A to be the maximum witness size raised to at least one. For an absolute C,
\[
               \boxed{\quad m_t\le \big((2p)^C A\big)^{\,1+5p/t}.\quad}       \tag{1}
\]
This is a restriction on the first alternative of [the fork count](fork_rank.md). For instance, if \(p/t\) is bounded and \(m_t\) grows faster than every fixed power of p, then so does the available witness size. At arbitrary t one has \(A\ge m_t^{1/(1+5p/t)}(2p)^{-C}\). The bound need not give a growing family at every threshold of that alternative. It supplies **no** exponent depending only on \(p/t\) in place of p in the polynomial factor.

In the two-label case any four gates give a **single genuine simple cycle** with four independently priced sections of the indicated kind, two going through y and two through z. Each of these sections has maximum at least t. A prescribed orientation of all four before finding the connections is unnecessary.

## 2. What happens in a light side carrying a mark

The sum of slot maxima on any simple G path is at most \(5p\). Apply [the ten-cycle path cover](shared_mark_scores.md#2-a-recurrence-using-the-whole-graph-path-bound) in T with each path edge covered at least four times. Set the marker weight to zero. Each marker cycle after opening has total price through p. Any other one lifts to a genuine cycle in the body, of order at most \(2p\) by disjoint approaches from the two body poles and using the longer arc. This proves the path bound independently of the number of vertices of T.

Take a cut S containing both marker ends and at least three sites. In any component H of \(G-S\), root its block tree at x. Use [the logical heavy and light test](expander_light_volume.md#2-rooting-after-an-arbitrary-payment). There are polynomially many components and heavy blocks in \(s+p\), where \(s=|S|\). Every site has at most \(O(s+1)\) maximal light sides attached by the component estimate. On a maximal light side U with attaching gate v there are exactly two edges from U to S, at different sites y,z of S, and no other exits except to v. This uses 3-connectivity of T with three sites held outside U. Each light side has a chain of at most \(5p\) blocks.

We count the maximal light sides that contain a marked link within \(U\cup\{v\}\). A side attached at x costs just one of the \(O(s+1)\) there. The others attach at nonentrance sites of heavy blocks. The sites on heavy bridges contribute only a polynomial term in \(s+p\). In a fixed heavy nonbridge block D, group such sides by y,z. Choose one side at each different gate of the group. These sides have disjoint interiors and no edges to one another, since they lie off the core, at different gates. In their true expansions all open stars are full. No incidence at an interior T site uses e, and all incident slots are included. Their supports miss the expansion of D except at their own gates.

Only \(O(\ln(2p))\) of the chosen gates in this group can fail the individual identification test at y,z. Indeed a duplicate or a dyadic after identification gives a path of power price between the two true names, using that part alone and possibly its own gate. Its price is through \(5p\) by projection at T visits. Two such failures at the same power give an actual cycle at twice that power, since even the gates are different. At a success the merged degree is exactly two and the gate degree into the part is at most two. Otherwise at most one site could be low in a strict dyadic-free graph, after pruning a possible opposite leaf. The lower bound two at the merger holds because the two real names are distinct and each sends at least one incidence. This proves the physical single-incidence assertion.

Take one of the indicated marked links f in \(U\cup\{v\}\). In the logical graph on \(U,v,y\) with edges meeting U, add a temporary edge vy. This graph is 2-connected. Deleting v leaves connected U with y and likewise for deleting y. If deletion of an interior site w disconnected, a separated component missing v and y would be separated in T by w and z. Thus a cycle goes through vy and f. Opening at vy gives the requisite passage, also when f is incident to v. Take the maximum on f and arbitrary genuine choices elsewhere. Interchanging y,z works for **the same f**. Hence the retained group qualifies in §1 and the original number of marked light sides is at most
\[
                               (s+p)^{O(1)} A .                 \tag{2}
\]
In this bound repeated gates cost only the polynomial component factor.

## 3. Paying at least one marked link at each step

At any T vertex the total number of incident marked links is \(O(p A)\). Indeed \(T-y\) is 2-connected. Deleting e too when still present leaves a connected graph whose blocks are a chain between the ends of e. An off-chain leaf block would contradict 2-connectivity before this last edge deletion. The chain has at most \(5p\) blocks by following a simple path. In each nonbridge block the different marked neighbors of y qualify in §1, and each bridge has only two sites. The same argument with just the block \(T-y\) handles a marker end y. This counts directly all marks at any S.

Start with S consisting of the two marker ends and one other site. Choose a component containing most of the remaining marks. At every subsequent stage take one component H of the complement with an entrance x reached by a saved simple G path, earlier sites all in S. Initially use any x and the trivial path. Among the rooted blocks take all first blocks containing a marked edge. These are heavy blocks or lie within a maximal light side counted in (2), so number at most \((s+p)^{O(1)} A\). Their open sides are disjoint and the marked edges of H are partitioned among them, including marked edges of a first block incident to its entrance. Keep a largest class.

Let D be this first block, u its entrance and f one of its own marked links. Go in H from x to u, missing D's whole open side. When D is nonbridge, take a simple cycle in D through u and f. This is possible by 2-connectivity. Add the approach and the cycle to S. Every cycle site other than u can be reached from u on the arc using f. Each remaining component of D has two distinct contacts on the cycle, hence one other than u. Each hanging part at a deleted nonentrance site of D can be entered through that site. For a bridge D use the approach and f, taking its nonentrance end in place of the available cycle sites. Thus every remaining component of the open side can be entered by one extension of the saved path **using f**. Only its last site is off the new S. No such reach was needed for the other branches at u. There are at most \(O(s+p)\) available components, by the size of the new cut.

More explicitly, at this visit the count of marks in H is bounded by
\[
                   (s+p)^{O(1)} A\,\big(A+m'\big)
\]
where \(m'\) counts marks in one eligible largest remaining component, zero if all empty. This uses the incident bound to discard the \(O(p)\) added sites and u. Continue only when \(m'>0\). The number of marked-block visits is at most \(5p/t\). All but the last add a marked f to the one saved path. At the final visit one can still follow the approach to u and reach a further site via f. Taking actual maxima on the resulting simple path pays t per visit. Throughout \(s=O(p^2)\), since each visit adds \(O(p)\) sites. Dividing the displayed recurrence by A and iterating on the resulting count plus one proves (1), including the initial component and marked-incident charges.

## 4. Four independent physical sections

In the second witness choose four different gates. In D there are two disjoint paths pairing them in **some** pairing, by partitioning them two and two and using Menger. For each path use a proper passage to y at one endpoint, to z at the other. This makes two y,z paths with disjoint interiors. The D expansions and all four chosen parts are separate except at the indicated gates and labels. Thus one genuine simple cycle uses both paths, and the choices on the four parts are independent at those fixed contacts. At price t on each in the lower-bound sense this charges at least \(4t\) on one cycle. At smaller scales one can instead use arithmetic choices individually available in the four menus. No conclusion here requires three incidences on one visit to a hub.

One distinction is important. A large ordinary topological fan of high-link endpoints need not use its designated expensive links. The two tests in §1 use the actual expensive marks. In the second test their passage choices after the temporary-edge arguments are always opened before they are used in a length comparison.

[Finite controls](radial_gate_layers_check.py) and [receipt](radial_gate_layers_check.txt) test both label choices through each marked link of a small light side, and the coverage of residual components by a marked-edge extension.
