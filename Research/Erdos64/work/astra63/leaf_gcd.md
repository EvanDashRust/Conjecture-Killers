# The one-exception terminal lemma for a leaf block

29 December 2026 UTC. Written proof using the [clean strands](clean_strands.md) decomposition. It does not assume that the boundary contacts have bounded prices. Its use is to turn a finite side into an all-pairs source of price changes without identifying the exterior labels in a new physical graph.

## Statement

Let \(B\) be a finite simple 2-connected graph of at least three sites with bare or active intervals as in [the series-parallel calculation](weak_series_parallel.md). At every bivalent except possibly one site \(x\), give a bare or active arm. All simple circuits and all simple paths between distinct armed sites with their two arms added avoid \(4,8,\ldots\) at every independent choice. Then between **any two distinct sites** \(s,t\) the difference gcd of the actual available through prices in \(B\) is one or two. Here the gcd is zero for a constant set.

An active edge of \(B\) supplies a unit difference. Subdivide that edge and link the new site disjointly to \(s,t\) in the 2-connected subdivision, giving a simple passage through the original edge. Thus assume every edge of \(B\) is bare. We need only these consequences.

1. There is no square or octagon in \(B\).
2. Two distinct armed bivalents cannot be joined by a two-edge path.
3. Two adjacent armed bivalents have bare arms. Otherwise the single joining edge and their arms have sign at most one. Thus any two distinct sites each belonging to a pair of adjacent armed bivalents cannot be joined by a six-edge path, since the arms give an octagon.

The third test need not hold for an isolated armed bivalent.

## Reducing to one exceptional strand

Suppose all simple \(s,t\) lengths agree modulo some integer \(g>2\). This includes a constant set. Root the reduced series-parallel-rigid decomposition at an additional \(st\) marker, as in [clean strands](clean_strands.md#decomposition-and-clean-pieces). Every subnetwork inherits the common-residue test by substituting arbitrary internal passages in one fixed exterior pole path. The root of the opened expression for \(B\) cannot be a series node since \(B\) is 2-connected.

Use the zero-exception assertion of that proof. Every subnetwork without an exceptional internal bivalent is a path of length at most three. Its proof uses only the absence of the two-step connection, squares and octagons. In brief, at a deepest parallel node all strands would have lengths one to three, equal by congruence, violating simplicity or the rule that stretches form a matching. At a deepest rigid node every internal edge of each band is stretched since \(g\mid 2w\) for its length \(w\). Each band therefore has two sites with a single stretched rung and bare unit incident links. Comparing the two entries at an end forces \(g=3\) and all rungs of length three. There is then a square for a single band or an octagon between consecutive rungs. A path of length above three has a two-step contact pair.

Consequently the exceptional bivalent \(x\) must be internal, different from both poles. Take the deepest nonseries node having it as an internal site. All links there are actual strands. Only the strand containing \(x\) can be exceptional, since a nonpole skeleton vertex in a rigid node has degree at least three. That strand has length from two to four. With four or more internal vertices the first four contain two disjoint distance-two pairs, and one would miss \(x\). At length four the three interior sites are \(x,a,b\) or their reverse, with \(a,b\) armed and adjacent.

A rigid node with a single exceptional link is constrained by the [one-hole calculation](clean_strands.md#the-single-hole-r-node). We detail the interface with test 3. If the hole is on an arm or a seam, ordinary bands have length-three rungs, by the bare end argument. A bare seam gives an octagon. For a sole exceptional seam, the six-step comparison runs between sites on the two length-three rungs. If the hole is an internal link of one band, the connected interior of that band is a path with two to four vertices. With just one band, both endpoints must meet both terminals. For at least three interior vertices the end on a stretch has both arms bare and the other has at most one stretched arm. The two resulting lengths two and at most four must coincide, a square. With just two vertices the hole residue is both signs of the differences of arm lengths at each terminal. This gives either bare arms forming a square or magnitudes two at both terminals and \(g=4\), giving an octagon. In the multiband case all ordinary rungs and all clean internal stretches have length three. As in the cited proof, the six-step comparisons run between such stretches or between the two sites of the same ordinary rung. Every six-step comparison in this **one-hole rigid calculation** therefore has both ends covered by test 3. No part of the more general unary-run bound for many exceptions is invoked.

The only possible rigid node has one band, skeleton \(K_4\) minus the marker, hole on a terminal arm, \(g=3\), hole length congruent to one and opposite rung of length three. Between the hole poles there is a four-edge route by the other arm at that terminal and the rung. At the deepest node the hole length would have to be four, making an octagon.

Thus the deepest node is parallel. Besides the exceptional strand there is just one ordinary strand by the clean parallel argument. If this other strand has length two or three, neither end of the exceptional strand can have an armed first interior site. It must have only \(x\) internally, so length two. Congruence forces the other length to be two too, a square. The remaining possibility is a direct edge and a length-four strand, with \(g=3\). Call this parallel node \(P\), with poles \(u,v\) and strand
\[
                              u,x,a,b,v.
\]

## No place to attach this last possibility

If \(P\) is the root, both its poles are bivalent and must have arms. The two-edge route \(u,v,b\) is forbidden. Otherwise take the next nonseries ancestor. The link containing \(P\) comprises \(P\) and two possibly empty flanks. All other links there are ordinary strands. Let \(r\) be the total flank length. The flank at \(u\) has length at most three. At \(v\) it has length at most one, since \(b\) already has an arm. Thus \(0\le r\le4\).

For a rigid ancestor the one-hole result gives a four-edge bypass of the link and requires \(1+r\equiv1\pmod3\). Thus \(r=0\) or three. With zero flanks the bypass plus the length-four strand makes an octagon. With three flanks the bypass, flanks and direct edge of \(P\) make an octagon.

For a parallel ancestor \(r\ge1\) by reducedness. Its other strand has length \(p\in\{1,2,3\}\), and \(p\equiv1+r\pmod3\). For \(p=1\) this gives \(r=3\), again making an octagon with the length-four strand. For \(p>1\) each flank has length at most one by the two-step exclusion at the outer poles. Thus \(p=2\) forces \(r=1\), giving a square with \(uv\), and \(p=3\) forces \(r=2\). In the latter case the bypass between \(u,v\) is \(u,s',c,d,t',v\), with \(c,d\) adjacent and armed. Then \(b,a,x,u,s',c,d\) is a six-edge path between sites with bare arms by test 3. This too is impossible.

No congruence \(g>2\) survives. This proves the claim. It does not require the arm prices themselves on a through path. They are used only to test a forbidden path between actual marks, one such test at a time.
