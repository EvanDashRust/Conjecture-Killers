# Losing at most two pairs per added name in an even word

29 December 2026 UTC. A finite argument strengthening the [even selection](even_word.md). It also gives an unrestricted length cut for ordered ladders. No order comparison, degree assumption or dyadic test enters.

## A sharp selection inequality

Take a circular word of **fixed occurrences** of p names, each occurring at least once. In each gap between fixed occurrences insert, in any given order, optional ordered pairs of names. There are m optional pairs in total. Write F for the multigraph with these pairs as edges and let r be its binary incidence rank, at most \(p-1\). Loops are allowed.

For each selected subset retain the graph on names obtained as follows. In a gap from u to v with chosen entries \((a_1,b_1),\ldots,(a_k,b_k)\), take edges
\[
            u a_1,\quad b_1 a_2,\quad\ldots,\quad b_k v .
\]
With \(k=0\) take \(uv\). Union over all gaps. The retained graph has even degrees exactly when the selected pairs do. There is a selection with even degrees and connected retained graph keeping **at least**
\[
                m-2r\ \ge\ m-2(p-1)
\]
pairs.

Write \(s_i\) for the selection bit of pair i. Work over the binary field. If an assignment x of bits to names is constant across every edge of the retained graph, then in every gap from u to v,
\[
              x_u+x_v+\sum_{i\ {\rm in\ gap}}
                          s_i(x_{a_i}+x_{b_i})=0 .              \tag{1}
\]
Indeed sum the equalities on all its retained edges. These are necessary conditions only, entirely sufficient for the following rank test. At \(s=0\) the system on x has rank \(p-1\) because the fixed word is connected. Choose a square minor of this size nonzero there. Its determinant P in the selection bits has degree at most r. In fact the linear terms in the matrix rows belong to the span of the incidence vectors of F restricted to the selected columns, of dimension at most r. Terms using linear parts in more rows have zero determinant by multilinearity.

Multiply P by \(1+L(s)\) for each member of a basis of the r parity equations \(L(s)=0\) at the names. Their product with P has degree at most \(2r\), still one at zero. Write it in the bits \(1+s_i\), reducing every positive exponent to one on Boolean inputs. In this multilinear polynomial choose a nonzero monomial of least degree. Set its variables to one and all other new variables to zero. No other monomial survives, so the product is one while at most \(2r\) pairs are omitted. This proves evenness. By (1) only constant assignments can now be constant on the components of the retained graph, so the retained graph is connected.

For sharpness take the fixed word of a tour of a tree with each edge doubled in opposite directions. In every gap traversing a tree edge insert that single ordered pair in the same direction. An even selection chooses both copies of every chosen tree edge. Both gaps then give loops, disconnecting across this edge. No pair can be chosen, while \(m=2r=2(p-1)\). Arbitrarily many optional loops at the start name of their gap can be included without changing this loss.

## An ordered-ladder application

Let C be a simple cycle with p pairs of mutually vertex-disjoint closed rail intervals. In each pair there are at least two rungs between corresponding sites in the same order after orienting the rails independently. They may be paths internally off C, mutually disjoint including their tips, with no edges of C. Give either rail a common coordinate increasing from 1 to its number of rungs, equal to the rank at each tip. Use any strictly increasing interpolation elsewhere and take the rails trimmed to the outermost tips.

Let A bound the number of rungs traversed in any one simple cycle. A link is a path between distinct C sites with interior off C, avoiding rung interiors, rung edges and C edges. Suppose k links are vertex-disjoint. Each has one designated source on a ladder at least six coordinate units from either end. On a common ladder all sources are separated by at least six in coordinate, even when on opposite rails. If a link joins sites of the same ladder their coordinates differ by at least five.

Then
\[
                          k\le 12 A+24p .                       \tag{2}
\]
Neither a maximum ladder size nor the link lengths occur on the right.

### Returns to the same ladder

For every same-ladder return form the closed interval of coordinates of the two ends, extended by two in each direction and clipped at the ends of the ladder. Select disjoint intervals greedily by decreasing original separation d, separately in each ladder. The selected intervals can touch neither each other nor any rail sites of the other ladders. A kept interval with separation d accounts for at most \(2d\) original requests, including itself. Indeed all their sources lie within an interval of length at most \(3d+12\) by intersection and clipping. Sources have spacing at least six and \(d\ge5\).

In such an interval orient the rails so that the **source** e is before the other contact f, reflecting if necessary. Use the two rail portions on this interval with their four end sites as ports. These are genuine disjoint paths, since each contains the rung tips with ranks strictly between e and f. A port may equal e or f. On each rail take the extreme sites of the rail portion for its ports. There is a spare rung strictly before e by the source margin. The number of rungs strictly between e and f is at least \(d-1\).

The following two alternatives each use at least \(d-2\) rungs, including at least two strictly between e and f.

1. Use the link to join the incoming side on the e rail to the outgoing side on the f rail. Join the other two sides by advancing along the rails and switching rails at the successive intermediate rungs, omitting at most one for the required ending side. This gives a through pairing.
2. Close the two incoming ends by the spare rung. Start at the outgoing end on the f rail, go back to f and take the link to e. Advance toward the other outgoing end, again changing rails at all intermediate rungs up to one parity omission. This gives two end caps.

The passages are disjoint in each case. Before e and after f the occupied portions on the two tracks are disjoint, and in the middle there is only one moving passage on the rails. The link leaves both rails in its interior. All counts apply with the exact same rank labels for either alternative.

Install the selected returns successively. At each step the two untouched rail portions on this interval still occur on a single simple cycle. Their exterior gives one pairing, so at least one of the two alternatives keeps the cycle connected. Earlier rungs remain. Thus \(\sum(d-2)\le A\) over all chosen intervals. There were at most \(4A\) same-ladder requests.

### Other links

Independently activate each ladder with probability one half. Retain links with active source and other endpoint outside all active rails. Some choice retains at least \((k-4A)/4\) links. With a positive number retained, pair their passive endpoints consecutively between active rails, losing at most one endpoint per gap or \(2p\) total. This gives
\[
                       m\ge (k-4A)/8-p
\]
ordered pairs of active ladder names. Use the active rail occurrences as the fixed word, with one name for the two rails of each ladder. The selection above keeps at least \(m-2p\) pairs and gives even degrees at the active ladders and connected retained graph.

Delete the intervening passive gap for each selected pair, using both links. On each active ladder group the selected source contacts in consecutive pairs along the common coordinate. Use disjoint strips around the pairs, with at least one spare rung on either side and two strictly between the contacts by spacing. The [six-port table](six_ports.md#a-local-calculation) applies on each strip, since an entire private rung path may replace a rung edge. Each strip can join all its incident circuits in a single assignment using at least one rung. An active ladder without sources has the two choices of straight rails or caps by its outer rungs.

Minimize the number of circuits over these choices. Every strip is visited by just one circuit by the table, so both rail occurrences of an active ladder belong to one circuit by following the intervening rail portions. This also holds on active ladders without sources by their two choices. The retained graph is connected. Its edges are exactly the exterior connectors and retained links between such names, with any passive stretches suppressed, so only one circuit occurs. Every switch used disjoint passages and the links were private, so this is a simple cycle. It gives \(A\ge m-2p\). Together these inequalities give \(k\le12A+24p\), proving (2).

## A linear cut, without a logarithm

On any given graph of possible links with the exclusions above, now permit **all** links from a specified list of sources, separated from each other and their ladder ends by at least 32 coordinate units. Still exclude destinations on the same ladder at distance less than five. There is a set of
\[
                              O(A+p)
\]
sites hitting all the permitted links. The sites can include terminals.

Around each source take the neighborhood on its ladder of all rail sites of coordinate distance less than five from it, including both rails. These neighborhoods are disjoint and sites in different ones on a common ladder are at least 22 units apart. Every site in one has distance at least 27 from the ladder ends. Use the graph with C edges, rung edges and open rung interiors removed.

First hit links to C sites outside all these neighborhoods. In the directed terminal version allowing C sites only as starts and ends, direct nonterminal edges both ways, edges at terminals in the permitted directions and a possible direct link from start to end. Vertex Menger gives a cut of size \(O(A+p)\) by (2).

For the remaining links remove C sites outside the neighborhoods and contract every neighborhood to one terminal, discarding loops. Every packing of vertex-disjoint paths between distinct terminals with no internal terminal again has size \(O(A+p)\). Indeed lift the paths to their actual endpoints. Either endpoint is now a valid source for (2), since the neighborhoods represented are all different. This use of (2) does not require a source from the original list.

Here is the elementary path-packing cut for this latter test. Take a maximal forest of nontrivial trees with degrees at most three whose leaves, and only leaves, belong to the terminal set. Its leaves and degree-three sites hit every terminal path. Otherwise a path missing them either adds a new tree or first hits this forest at degree two, allowing the prefix to be attached. Each tree with l leaves contains \(\lfloor l/2\rfloor\) vertex-disjoint paths between distinct leaves. Root after subdividing an edge, work from leaves upwards and pass at most one unpaired leaf to the parent, joining two forwarded leaves whenever both are available. Undo the subdivision. Since \(2l-2\le4\lfloor l/2\rfloor\), the cut is at most four times the packing bound.

Keep the nonterminal cut sites and add only the original source of each cut neighborhood. There can be links from surviving sources into these cut neighborhoods. Hit all of those by the same directed Menger argument as above with destinations anywhere in these neighborhoods. Such destinations are always distant because their associated sources were cut. All remaining permitted links between neighborhoods would have avoided the contracted cut, impossible since each original link has no internal C vertex. This proves the claim even when a single neighborhood has arbitrarily many sites.

For example in a physical graph of circumference c, take actual mutually disjoint rungs of lengths at least D. Then \(A\le c/D\) and the cut costs \(O(c/D+p)\). For logical slots with the assumptions of [the price trim](route_trim.md) one can instead take \(A=O(M/J+L^2)\) when every designated slot has true maximum above J, giving cost \(O(M/J+L^2+p)\). These cuts pay for sites only. They neither pay for all arms ending at a cut site nor guarantee long rungs in a particular graph.

The [finite controls](check_sharp_even_word.py) and [receipt](check_sharp_even_word.txt) check the word selection, sharp examples and both same-ladder layouts. These are checks of finite instances alongside a written proof.
