# A lower bound on how many exterior vertices a repair needs

2 January 2027 UTC. Unconditional consequence of the [all-level construction](FullPhase.md). The example is still a graph with many degree losses. This tests an explicit way of trying to eliminate those losses. Nothing in the proof assumes a bound on the degree of the added vertices.

## 1. Every pair in different deep regions has a large true interval

Use \(w,b,h,Q\) of FullPhase and let G be its physical graph, of order n. Put \(m_0=8192\). Consider any two disjoint main occurrences of height at least r, and vertices x,y each inside a descending main occurrence at least r levels below the respective tops. Here \(r\ge m_0\). No prescribed branch is required at a binary choice. At a unary step we do require the target to be on the continuing side for these r levels.

At each of the r levels on one line, from the entering pole traverse the opposite branch and take a lead into the desired child at the other pole. At a unary level i the competitor offers all of \(A_i\). At a binary level i the immediate child on the competing side is at a special unary level, so we can use all of \(A_{i-1}+2\). The latter statement works for either special color. All these traversals are independent. Every chosen terminal-to-terminal branch traversal is openly disjoint from the continuing network, which has two genuine leads. The arriving pole after all r levels is fixed. From there use a prefix of a through path in the remaining main occurrence to the target, costing at most \(1.01Q\). The same construction can begin at either top pole.

All the A sets have a full interval of width \(w/16\) in each b-block starting at \(2b,3b,\ldots,Q-b\). In the first \(m_0\) competitors use the interval in the first such block. The summed width is \(8192w/16=2b\). In each remaining competitor now use all the indicated low choices. Their consecutive gaps are through \(2b\), and the difference of their maximum and minimum is at least \(Q-4b\), also after a shift. Thus each arm from either pole to its target gives an actual interval starting by
\[
                         (3b+3)r+1.01Q
\]
and of width at least \(2b+(r-m_0)(Q-4b)\). This argument needs just one arm per region.

Join the disjoint regions by a shortest path in G. It meets both at ports and nowhere else. The circumference is at most \(2.02Q\) from the root through maximum and the two disjoint approaches. The connection thus costs at most \(2.02Q\) by 2-connectivity. Consequently **all these cross pairs** realize every integer in
\[
        [\,\lceil(6b+6)r+4.04Q\rceil,\quad
                               2(r-m_0)(Q-4b)\,] .              \tag{1}
\]
An inverted interval would be empty. The paths are genuine even when the endpoint is the arrival site itself. The choice of entrance was made after taking the connector.

## 2. Repair by attaching new vertices

Take \(r=8300\). Formula (1) contains \([6Q,200Q]\) on the stated parameters. Hence two such sites in different regions cannot be joined by **any new path** of length \(1\le j\le128Q\) openly outside G in a simple dyadic-free supergraph. Indeed for \(j\le122Q\) take the old price \(128Q-j\), and otherwise \(256Q-j\). Both choices are inside that interval in their respective cases. A new direct edge is included. The old paths are longer than one, so there is no double-edge issue at this last test.

Let d be the number of binary levels. The graph contains at least \(k=2^{d-8300}\) disjoint main occurrences at height 8300, since there are at most 8300 binary levels at or below that height. Work with the actual integer count if greater. Select one original bivalent strictly inside a height-zero descendant of each of these k occurrences. Such sites occur in a five-cycle or an equal-length network there. To turn G into an **induced** subgraph of a graph of minimum degree three, each of these vertices must acquire a new neighbor outside G. In a dyadic-free extension the k chosen neighbors must be distinct, and their pairwise distances inside the added graph must be greater than \(128Q-2\), with infinite distance allowed.

If c components of the added graph meet these k sites then the total number of added vertices is at least
\[
                        \boxed{\quad k+(k-c)(64Q-1).\quad}     \tag{2}
\]
Indeed in a component with at least two selected sites their radius \(64Q-1\) balls are disjoint and each has at least \(64Q\) vertices along a shortest path toward one of the others. A singleton contributes one. At least \(k-c\) selected sites lie in nonsingleton groups. This proves (2).

Since \(2^d\le n\le 2^d\,\operatorname{poly}(Q)\) and \(d=\Theta(Q)\), the number of required **new neighbors** alone is \(n^{1-o(1)}\). It cannot be supplied by a bounded number of hubs, by subpower many new labels, or even by \(n^{1-\epsilon}\) labels with fixed positive \(\epsilon\). The assertion is for induced extension or for any extension in which the specified sites acquire exterior neighbors. It does not exclude repairing a site by a new edge **inside** its own region or changing the old network.

## 3. Almost every pair in the actual example

Fix \(0<\theta<1\). At level \(j=\lfloor\theta h\rfloor\) take all main occurrences as regions. Use \(r=\lfloor j/2\rfloor\) in (1) and keep inside each region the union of all continuing occurrences at height \(j-r\). The number of binary levels through any height \(l\le h\) is \(ld/h+O(b)\) by the equal periods \(5b\), also allowing an incomplete final period. In particular the number of vertices outside this retained list is at most
\[
                 2^{(1-\theta/2)d+O(b)}\operatorname{poly}(Q)
                               =n^{1-\theta/2+o(1)}.
\]
To see this, count all nodes above the indicated lower height, with their direct costs including the complete private caps. Each has polynomial cost, and every level has at most \(2^{d-(j-r)d/h+O(b)}\) nodes. Each region at j has order at most \(2^{\theta d+O(b)}\operatorname{poly}(Q)=n^{\theta+o(1)}\).

Discard pairs involving any omitted site, and pairs in the same region. For some \(\sigma_\theta>0\), all but at most \(n^{2-\sigma_\theta}\) pairs now have a **common interval** of actual prices from \(o(Q^2)\) up to \(c_\theta Q^2\), by (1), even though no cycle has length greater than \(2.02Q\). This proves the lower bound \(\Omega(Q^2)\) on the longest free path in this family. Its upper bound \(O(Q^2)\) follows by splitting any simple path at the successive visits to a shortest route between its ends, as in PhaseTree §5. This is a physical example of the conflict between a long price list and simultaneous returns. Its large low count excludes it from the hypotheses at a minimum.
