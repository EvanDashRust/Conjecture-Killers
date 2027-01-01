# What can remain outside disjoint ordinary bodies

1 January 2027 UTC. This concerns the small-boundary exit from the [extremal extraction](opposing_blocks.md). It gives a structural restriction at a true physical order minimum. The bodies need not have the same order, prices, or interior degrees. In particular a complete covering by vertex-disjoint ordinary bodies forces a **single physical series ring**. Large degrees at the joins do not supply another complete covering.

## 1. Suppress only the private interiors

Let H be 2-connected and of minimum order in either the ordinary or one-defect class, secondarily of minimum edge count. At an ordinary minimum with a cutvertex work separately in its two true one-defect lobes when the edge comparison is licensed there. Write \(r_v=3\) except at the original defect if any, where \(r_v=2\).

Take a nonempty vertex-disjoint list of actual 2-connected subgraphs, each with two ports of degree two inside it. Every nonport has degree at least three there and all its H incidences stay in the body. Every edge not assigned to a body is an exterior edge. In particular an additional edge between the two ports, if omitted from a body, is exterior. No other condition is imposed on the ports. Let S be the actual vertices left outside these bodies, \(s=|S|\). Denote the counts of vertices of degree two, three, and at least four in S by \(s_2,s_3,s_+\).

Both ports of every body have at least one exterior incidence. Otherwise a site outside the body can attach only through the other port, contradicting 2-connectivity. If there is no outside site the only available extra edge uses both ports, and without that edge H would have two bivalents. Thus the true defect, if present, lies in S.

Use an auxiliary multigraph retaining all exterior edges and replacing the interior of each body by a single link between its ports, which records that body. Keep all sites of S. A port with one exterior incidence is now of degree two. All other ports will be called junctions. Write p for their count. They have degree at least three in this multigraph, and at least four in H.

If S and the junction set are both empty, the connected multigraph is a cycle alternating body links and exterior edges. This includes two parallel edges if there is a single body with a direct exterior return. It is precisely a single series of actual bodies with single joining edges, closed into a ring.

Otherwise suppress every degree-two **port**, keeping the junctions and all S. Write E for the resulting number of edges including multiplicities. Each resulting edge is either a real exterior edge or an entire chain of linked bodies joined by exterior edges, with endpoints among the retained sites. The internal portions are disjoint and no H edge leaves any open portion except to its endpoints. At an endpoint a chain takes one incidence if it starts with an exterior edge, and exactly two if it starts with the endpoint's own body.

A loop with nonempty open part is impossible unless its base is the only retained site and there is no other edge. Otherwise its removal as a vertex of H separates the open part from the rest. The exceptional loop gives the same ring with one additional site, necessarily the sole bivalent. Indeed a junction would have auxiliary degree at least three. There is no empty loop by simplicity of H.

## 2. Each remaining chain has to be necessary at a real endpoint

Outside the ring outcomes,
\[
              \boxed{\quad p+4s_+\le 3s_3+2s_2,
                           \qquad E\le 6s_3+4s_2 .\quad}          \tag{1}
\]
To see this consider omitting one chain between two different retained endpoints. If its open part is nonempty, delete all those open vertices. No other retained vertices can lose degree. If both endpoints still had degree at least their \(r_v\), this would give a strictly smaller graph in the same witness class. A chain with empty open part is a single real edge, where the same implication follows by the edge tie-break. The argument uses no assertion that the smaller graph is connected, and no new cycle is created.

Consequently every edge uses at least one incidence whose removal would drop its endpoint below \(r_v\). At S sites each incidence uses a single edge, giving at most \(3s_3+2s_2\) possible charges. At any junction only the one chain using its own body could qualify, and then only if its H degree was four. If \(p_4\) is the number of such junctions,
\[
         3p+4s_++3s_3+2s_2\le2E,\qquad E\le p_4+3s_3+2s_2 .
\]
These prove (1), even with \(p\) on the left of the first bound strengthened to \(3p-2p_4\).

In particular when S is empty, the nonring case is impossible. In a partial cover, every selected body belongs to one of at most \(6s\) actual strings. Suppression has kept all physical vertices available for the deletion test. There has been no replacement of a real path price by one in an auxiliary graph.

## 3. The price consequences

Now require each selected body to have order strictly below the one-defect minimum N. In each string the interbody joins are real edges. The string begins or ends with the respective terminal body if the endpoint is a junction using its own body. Exterior leads at either end may simply be frozen. Thus the [simultaneous substitution](serial_neighborhood.md#1-the-two-charges) applies. Each body whose maximum p is greater than a fixed D satisfies \(p\ge16V(d+1)\) by [the strict fixed-ratio comparison](radial_uniform_detour.md), with V the bounded donor order and d this body's minimum. Choose V first as in [the bare leaf argument](../../astra63/ratio_donors.md#fix-the-donor-before-the-gap-threshold). Each band \([P,2P)\) above D contains only \(O(1)\) such bodies on any one string. On a ring use [the same comparison there](ring_receivers.md#4-how-many-large-blocks-and-what-is-forced-near-the-first-gap), since every chosen body is always traversed by the crossing cycle and exterior interfaces are preserved. For rings of boundedly many constituents use the trivial count.

Thus among **all** the selected bodies,
\[
  \#\{i:D<p_i\le T\}\ll (s+1)\ln(2T),\qquad
              \sum_{i:D<p_i\le T} p_i\ll (s+1)T                 \tag{2}
\]
at \(T\ge2\). Every small-price body has bounded order \(V_D\), and their interiors are disjoint. At either physical minimum their number in this cover is \(O(n)\). A useful improvement for a cover with \(s=o(n)\) is \(o(n)\), as follows. For each nonempty string choose one passage in every body, concatenate, and discard both retained endpoint vertices. These paths are disjoint in the original 2-connected H. In the ring open a real crossing cycle at one edge. Each chosen body contributes at least one edge, and deleting the endpoints of strings costs \(O(s+1)\) sites. Thus, using [the uniform path estimate](radial_uniform_all.md#1-statement-and-order-convention) with at most one original low site, the **total number** of bodies is
\[
                        O\big(n((s+1)/n)^\delta\big).
\]
For the qualitative \(o(n)\) here the [separate weak test](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md) suffices. One may take \(p_i\) on every body for this path calculation as well, giving the same bound on their whole sum.

In particular if every selected body has order at most A, \(A\ge3\), then
\[
                         \boxed{n\ll (s+1)A\ln(2A).}             \tag{3}
\]
Indeed the large-price bodies cost \(O((s+1)A\ln(2A))\) by (2). The bounded-price ones cost \(o(n)\) along any contrary sequence, which would have \(s=o(n)\). Constants are unevaluated. This is a vertex count against **uncovered** sites at arbitrary degrees. It cannot be used with a count of nominal ports when some of the bodies overlap, even at a single port.

[Finite controls](union_check.py) and [receipt](union_check.txt) test assignments in real cuts, the incidence costs of suppressing actual paired nodes, and integer interval propagation after selecting the initial positions. The degree fixtures use diamond graphs with four-cycles to check the separate deletion implication. The interval fixtures use direct sums at small orders. None is claimed to realize all minimum hypotheses.
