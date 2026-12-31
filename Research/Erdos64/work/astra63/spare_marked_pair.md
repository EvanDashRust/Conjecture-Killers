# Prescribing both marked bivalents with one spare elsewhere

31 December 2026 UTC. Written two-terminal consequence of [the clean strand calculation](clean_strands.md#decomposition-and-clean-pieces), in a setting with no minimum or logarithmic scale. No pentagon restriction is needed.

## 1. Statement

Let B be finite, simple and 2-connected, with **no square or octagon**. All bivalents except possibly one v are marked. Require no simple path of length two between different marks. For **any two prescribed marked bivalents** a,b, the simple a,b path-length menu in B is nonconstant and its difference gcd divides two.

It is enough that the assumptions hold for marks at the relevant bivalents. Extra marks can be dropped. In particular when adding a real or test apex to these sites gives a dyadic-free graph, the two-step condition holds. No passage in the proof traverses any such apex.

## 2. Consequences of a common modulus

Suppose all a,b prices agree modulo \(g>2\); take \(g=3\) for a constant menu. The cycle case is impossible. On a cycle of length at least three, all but at most one site marked includes two marks with a common neighbor. If the exception v is absent use [the zero-exception theorem](clean_strands.md#decomposition-and-clean-pieces) with terminals a,b. It would force B to be a path. Thus v is present and is different from a,b.

Use the reduced SPQR decomposition as in that same theorem, rooted at an additional virtual edge ab, allowing a direct real edge in parallel. The root after opening is not series, since B is 2-connected. In each child the through prices have a common residue modulo g by substitution. Any child with v **not strictly inside it** is an ordinary path of length at most three by the zero-exception proof. Indeed every strictly internal bivalent of that child has all its B incidences there and is marked, and the zero-exception proof needs only the two-step condition. In a rigid or parallel root, v lies strictly inside one child link since all nonpole skeleton sites have degree at least three. Call that link exceptional. All other links are ordinary. The ordinary links of length two or three are called stretches. Their interiors are marked, so stretches form a matching at the skeleton sites.

Recall two facts for a rigid opened skeleton with poles u,w from [the band decomposition](clean_strands.md#decomposition-and-clean-pieces). Its bands are connected on at least two nonpole sites, with two joins between consecutive bands having distinct ends on each side. Contracting the two outside shores of a band gives a simple 3-connected local completion with one distinguished pole edge. Every link internal to a band has \(2l=0\bmod g\) for any representative transit length l. In particular each **ordinary** internal link is a stretch. Where there is no internal exceptional link, the band consists just of two vertices and one ordinary rung, since the stretches are a matching. Its local completion is \(K_4\). Links incident to a vertex of that rung, other than the rung itself and the possible exceptional link, are bare.

## 3. Opening B

An ordinary branch from a to b in a parallel root is a direct edge. Length two is excluded by the two marks at its ends. At length three an internal marked bivalent is two steps from a. Thus a parallel root necessarily has the direct edge ab and one exceptional branch.

A rigid root is impossible. It has two entries from a, since a is bivalent in B. No nonpole vertex reached by an ordinary entry is incident to an ordinary internal rung. In fact the entry would have to be bare by the matching rule, putting the first rung mark two steps from a. If the exceptional link were an entry, the entire first band would be ordinary internally, and the other entry would violate this restriction. Consequently both entries are ordinary and their two different ends lack ordinary internal links. Connectivity of the band forces the exceptional link to join these two ends, and they have no other internal neighbors. The first band therefore consists of just these vertices. The same argument applied at b forces this same link to be internal to the last band. Thus there is just one band and the local completion is \(K_4\).

By \(2l=0\bmod g\) on the exceptional rung alone we do not yet have \(l=0\bmod g\) for even g. Instead observe that the two entry lengths are each one or two: three is excluded by the mark at distance two from a. Comparing arrival at either rung endpoint directly or via the other, using the same continuation, gives an entry difference congruent to l. If it has absolute value one this would imply \(g\mid2\). Thus the entries agree exactly, and both are bare by the matching condition. The same applies at b. These four edges give a square, impossible.

We must therefore be in the parallel case with ab. The connected graph \(B-ab\) is a chain of blocks from a to b, including bridges. Indeed a side off the chain would still hang in B. Any nonbridge block on the chain has its two successive contacts as terminals and has all noncontact incidences retained. Its transit prices agree modulo g. The zero-exception result forces v to be an **internal** bivalent of that block. Thus there is at most one nonbridge block X, and there must be one since B is not a cycle. The two leads from a,b to X have positive lengths by bivalence at a,b. Both have length one. An internal site next to a on a longer lead would be marked since v is inside X, and would be two steps from b using ab. Use the reverse test at b.

Write x,y for the lead ends in X. Every x,y passage length in X is
\[
                              -1\pmod g,                       \tag{1}
\]
since adding two gives a price congruent to the single edge ab. No marked bivalent of B other than a,b can be adjacent to x or y inside X, by the same two-step restriction.

## 4. Opening X

If X is a cycle, its sites other than x,y,v are marked. On each of the two arcs from x to y, any internal neighbor of x or y would have to be v. Thus one arc is a single edge and the other uses v alone. This contradicts (1).

Otherwise use the same expansion at x,y, with the sole internal exception v. Every **ordinary** link from x or y must be bare because of the last observation of §3. The root is not series since X is 2-connected. In a parallel root there is an ordinary branch with length one, impossible by (1). Consider a rigid root.

If the exceptional link is outside the band interiors, all bands are ordinary pairs. If it is internal to one band, the link graph within that band is a matching of ordinary rungs plus the one exceptional link. By connectivity it is a tree, possibly just the exceptional link. In either case all ordinary **noninternal** joins are bare: when not at x or y, such a join touches an ordinary band and hence a rung endpoint. In the special band with the internal exceptional link a leaf of the tree is adjacent to both local poles, since its internal degree is one, the local completion is simple and its degree is at least three.

There is always a simple x,y path that avoids the exceptional link, traverses **one** vertex in each band, and otherwise uses only the bare joins. If all bands are ordinary, their successive pairs are joined by two disjoint links. From x to y take either of the two straight routes, choosing one avoiding the exceptional link in case it lies on a route. If one band has the exceptional link inside it, select a leaf there. Its two local pole incidences continue in both directions through the ordinary pairs up to x and y. This proves the assertion in both cases.

If there is just one band, the length-two x,y passage already forces \(g=3\) by (1). With an internal exceptional link, every leaf of the band tree has two bare joins to x and y. Two leaves give a square. With an exterior exceptional link there are two band sites, an ordinary rung necessarily of length three by \(2l=0\bmod3\), and four polar arms of which three are bare. Take the crosswise entry and exit avoiding the exceptional arm. The resulting x,y passage has length five, giving an octagon with the two leads and ab. Thus one band is impossible.

With at least two bands there is an extreme ordinary band with both links to its **actual** pole bare. Indeed the one exceptional link can be internal to at most one extreme band, or it can affect the two polar links at at most one end. Compare entering a chosen rung endpoint directly from that pole or via the other endpoint and the rung, with a common continuation using just one outgoing join to the opposite pole. Such a continuation exists through the intervening pairs, using the other side of the band list if the chosen pole is y. More generally one can pass through any special band by connectivity of that band. Thus the ordinary rung length is zero modulo g, forcing length three and \(g=3\). Now every ordinary internal link has length three by \(2l=0\bmod3\).

Two ordinary bands cannot be consecutive with both intervening joins bare: their two rungs and both joins give an octagon. Consequently there are at most three bands in total when the exceptional link is internal, and at most two when the exceptional link is outside the band interiors. More precisely in the former case only one band contains the exceptional link and at most one ordinary band lies on either side. The straight passage above thus has length three or four. Neither agrees with (1) modulo three, the final contradiction.

[Local arithmetic checks](check_spare_marked_pair.py) and [receipt](check_spare_marked_pair.txt) cover the polar residues, exceptional positions among bands and polynomial doubling in binary examples. They do not prove the graph reductions, projection or limit statements.
