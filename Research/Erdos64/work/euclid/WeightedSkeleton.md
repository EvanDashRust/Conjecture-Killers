# Counting skeleton vertices with arbitrary positive link prices

2 January 2027 UTC. A finite graph result independent of dyadic exclusion, arity and minimum order. It bounds logical length directly by price cardinality up to a scale count. Its uses of a cycle cover are on a genuine simple 3-connected graph.

## 1. Statement

Let R be simple and 3-connected and fix \(e=xy\). Give each other edge a positive integer weight. Use **undirected** weights. Let k be the number of distinct weights of simple x,y paths in \(R-e\), M the largest such weight, \(K=k+2\). Then every such path, of any price, has at most
\[
                     10^{55} K^{55}(1+\log_2 M)               \tag{1}
\]
edges. The longest simple path in R has at most five times that many edges, by the cover in §4 applied with unit weights. For actual expansions we can take any one positive physical price per link. This allows (1) with the full price count and full maximum as upper bounds. The result concerns logical steps and cannot bound the length of an unpriced subdivision inside one link.

We use real coordinates along paths, namely the actual cumulative edge weights. Everything through §2 also works with real positive weights. Signed savings on a reference path P have the form \(|P|-|Q|\), where bars denote total weight. We never require P longest here.

## 2. Two elementary bounds on arbitrary paths

**Short approaches to one path.** Fix a simple path P whose endpoint price count in the working graph is at most k. For \(r>0\), the P sites inside any metric ball of radius r in that same graph can be covered, on P in its own coordinates, by at most \(100K^4\) intervals of length \(100r\). They need not form one contiguous arc.

First bound all P links of price at most q and strictly cheaper than their P span. Links have different P tips and no other P visit. Take a maximal subfamily with disjoint open parts and left tips pairwise farther than \(10q\) apart. Their closed spans can be hit at at most k coordinates. Otherwise k disjoint intervals give at least \(k+1\) prices by independent shortening. Use the earliest-finishing interval algorithm. At one hitting point and one positive saving, the right tips increase strictly with the left ones. Against the earliest span the other links all interlace except for at most one equality at its right end. The reversal formula (2) of [RigidPrices](RigidPrices.md) gives distinct **signed** savings. Hence there are at most \(K^3\) selected links.

Unselected starts are within \(10q\) of a selected start or their link meets a selected open interior. For each selected link consider all links meeting its open part. Take the earliest left tip in the group. Every other left tip can be reached from it at price at most \(3q\) by following the two links and the intervening portion of the selected one, otherwise off P. Erase loops. The coordinate displacement is a member of the signed saving set plus a number in \([0,3q]\). Thus the group has all its starts in at most k intervals of length \(3q\). Reflect P to bound the other tips as well. Together at most \(4K^4\) intervals of length \(20q\) cover both sets of tips. This argument charges a whole set of intersecting approaches without assuming that its links are usable together.

Take a single P vertex in the ball if present. Each other one is connected to it at cost at most \(q=2r\). After the last strictly positive-saving link between successive P visits the remaining displacement is at most q. If none occurred, the entire displacement is at most q. Enlarging the tip intervals and adding one around the first vertex proves the claim. The ball must allow these actual connecting paths in the priced graph.

**Contacts of a component.** Take a component Z off P with t distinct P contacts. Then \(t\le 20K^3\). Append one edge for each contact as a separate leaf edge to a spanning tree of Z. Group the ordered contacts into disjoint triples. In each some pair gives a nonzero signed saving along the tree, by strict pendancy of the middle leaf. A private family of the indicated tree paths from different triples has at most \(k-1\) members: their P intervals are disjoint and each offers a nonzero signed change. Therefore at most \(k-1\) tree sites suffice to meet all the indicated paths. For the tree fact root arbitrarily and take a path with deepest top vertex. Every remaining path meeting it contains that top vertex. Hit there and remove the intersecting paths, repeating. None of the tree contacts is used by two different triples; the hitting sites may be taken internal to the trees' chosen paths whenever the selected top is a pendant tip by moving to its neighbor.

At one hitting site z use the first and last of its assigned triples. For each chosen tip i of an intermediate triple, one of the two designated tips a of the first triple and one tip b of the last triple lie in directions different from the direction of i at z. Indeed each designated pair goes through z. Thus both routes from i to the respective tips go through z. With \(l_j\) the length to z, their signed savings are
\[
                       i-a-l_i-l_a,\qquad b-i-l_i-l_b .
\]
Their difference determines i once a,b are fixed. There are at most \(4k^2\) such intermediate positions, by the choices from the two extreme pairs. Counting the two extreme triples at each hit and the ungrouped sites proves the bound. For a single-edge chord treat the two contacts separately.

## 3. A large component price has a private edge that costs money

On P now take Z off the path in \(R-e\), with its true anchor edges. A Z passage has different P ends and a nonempty open part in Z. Between any fixed two contacts the count of proper passage prices is at most k, by substitution. Suppose their maximum over all pairs is \(m_Z\ge r\), and take a realizing path L. There is an edge of L such that **every Z passage containing that edge**, at any contact pair, costs at least
\[
                                  b=r/(10^6 K^5).              \tag{2}
\]

To prove this, regard Z with just the two contact ends of L added, retaining all edges meeting Z at them. This graph has at most k prices between those two ends and L is a longest path in it. For each other contact the possible first hits on L along approaches otherwise off L, with internal sites in Z, give at most \(k^2\) internal locations by [the two price identity](ComponentPrices.md#1-the-endpoint-identity). Include the two poles of L separately. Thus at most \(2+20K^3 k^2\) coordinates can be first hits by Z passages.

For any passage costing at most b, all visits to L after its first hit, up through the last, are within displacement b of a first-hit location or of a tip of a strictly shortening L link of price at most b. Split between successive hits and take the last such shortening, separately up to each hit. An internal crossing cannot use a third contact because the Z passage is proper. Section 2 gives a cover of the positive tips by \(4K^4\) intervals of length \(20b\). Moreover any edge of L **used** by the passage has length at most b. Enlarge each first-hit and tip interval by \(2b\) on either side. Their total length is at most
\[
                   (2+20K^3 k^2)4b+4K^4\cdot24b<r .
\]
Some point of L in an open edge is outside the cover. That edge has the stated property. We use no simple-path extension through an intermediate anchor. A chord with price in \([r,2r)\) is already such an edge.

## 4. A bounded number of contacts in one ball and price scale

For a fixed P in the test, consider any list of Z supports and chords, one occurrence per support, with maximum in \([r,2r)\) and with at least one tip in a given P interval of length \(20r\) for each support. We claim the number of **different anchors** touched by this list is at most \(10^{45}K^{34}\).

Choose in each support one maximum path and its edge of §3. Every site on such a path has distance at most \(24r\) in \(R-e\) from a common P site w, taking w to be one of the indicated starting contacts. Reach a tip inside the given interval along P, then use a Z passage from it to one of the maximum ends at cost below \(2r\) if necessary, and follow the maximum passage. This only constructs a walk for a distance bound. For a chord the same bound is immediate. In particular all maximum tips are covered on P by \(100K^4\) intervals of length \(2400r\), by §2.

Choose a maximal sublist with distinct maximum tips across all chosen supports. All maximum tip pairs have coordinate span at least r **if P is longest**. For other P, a span shorter than \(r/2\) gives a signed saving at most \(-r/2\). The spans of such negative choices are hit by at most k sites by the same independent-change argument. For the others, span at least \(r/2\) allows partition of the tip cover into bins of diameter less than \(r/2\). More explicitly take regular bins of width \(r/4\) over all P, and retain just bins meeting the tip cover. There are at most \(10^6K^4\) retained bins. For the negative short spans use instead the order around their assigned hitting site, treating equality at the site separately (at most one per site in the matching). All other such pairs have one tip on each side in disjoint ranges. Thus the matching splits into at most \(2\cdot10^{12}K^8\) classes with the two tip lists in separated coordinate ranges, plus at most k singletons.

Within a class of size N, take at least \(\sqrt N\) maximum passages in monotone order on the two ranges, reversing the order on one if necessary. They have pairwise different tips and private open parts. A simple skeleton path can traverse them in succession using successive intervening subarcs of P on the two ranges alternately. The path contains all the selected representative edges.

By Locke's path covering in [RigidPrices §2](RigidPrices.md#2-a-weighted-length-bound-and-a-cost-rule), some simple cycle of the **original R** contains at least two fifths of these particular edges. If it uses e take its complementary x,y path. Otherwise approach from x,y disjointly and take the arc containing more of the specified edges. Thus there is an actual x,y path Q in \(R-e\) through at least \(\sqrt N/5\) of them. The approaches stop on first reaching the cycle, so none of its edges is needed for access.

Each of those edges belongs on Q to a whole passage of its own support, of price at least b by (2). In fact between consecutive P visits, any Q portion using such an edge stays in that Z or is the corresponding chord. These portions have disjoint open intervals of Q. At least one site on each selected portion is in the ball of radius \(24r\) about w, by the representative edge. Apply §2 to Q: these sites lie in at most \(100K^4\) intervals of length \(2400r\) measured on Q. At most \(2+2400r/b\) portions of length at least b with disjoint interiors can meet each such interval. This gives
\[
                      \sqrt N/5\le 100K^4(2+2400r/b).
\]
Hence \(N\le 10^{25} K^{18}\). Counting all classes gives at most \(3\cdot10^{37}K^{26}\) matched pairs. Every unmatched support had a maximum end in the matched tip set. At a fixed matched tip assign every other contact of these supports to any one such support containing both. Choose one per support, apply RigidFans §1 at that tip and charge up to \(20K^3\) contacts per support by §2. Including the matched tips themselves and all contacts of the matched supports gives at most
\[
             3\cdot10^{37}K^{26}\left(20K^3+
                                     2(1+100K^4\cdot20K^3)\right)
                                \ \le\ 10^{45}K^{34}
\]
different sites, as claimed.

## 5. Summing over scales

Any Z off P has at least three contacts by 3-connectivity, since P has at least three anchors. Some link in Z gives a nonzero signed saving. At a given scale \(r\le m_Z<2r\) every positive link tip is covered in §2. For a negative link at this scale (link price below \(2r\)), its span is below \(2r\). Pick one such link per support when needed. The negative spans have a transversal of fewer than k sites by independence, covering their tips by intervals of length \(4r\). Thus the supports whose maximum is in this band and which have a nonzero-signed offer have a contact in one of at most \(10K^4\) intervals of length \(20r\), splitting the positive-tip cover at scale \(2r\) into two pieces per interval.

For zero chords, each must have **some** crossing link with strictly interlaced tips. Delete both chord ends in R, and connect an internal P anchor to an external one. There is at least one of each by simplicity, since the chord is not e. The first exit to an anchor of the other part supplies the link. If it uses the formal e, both of whose ends are on exterior flanks or at the deleted vertices, it could not be this first exit. When the crossing link can be priced nonzero, either it is already counted or its support is a Z counted above. The two-link reversal bounds an overlap distance by an element of \((\mathcal D-\mathcal D)/2\), with \(\mathcal D\) the global signed saving set. Thus per charged tip at most \(2k^2\) possible opposite chord ends, and for each such end RigidFans §1 bounds the other end.

For a crossing of two zero chords their **union of spans** has a nonzero change by reversal. Any disjoint family of such unions gives independent changes. Fewer than k sites therefore hit every union. At least one chord in each crossing has a span containing a hit. On any fixed price scale each such stabbed zero chord has a tip within \(2r\) of a hitting site. Count those by §4 first, then pay the remaining crossing zero chords by the same overlap and hub count. This also covers cases with an exact zero-priced change in a Z because that support has some nonzero change on a different pair.

Every internal anchor has another incident edge in the 3-connected R. On the path it therefore occurs in a counted support. Summing over at most \(1+\log_2 M'\) dyadic bands, with \(M'\) the maximum price of any P link, gives the result using that \(M'\le M\) by substitution. Indeed the per-band count including the stabbed zero chords is at most \(12K^4\cdot 10^{45}K^{34}\); the further crossing and hub payment multiplies the sum by at most \(1+2k^2\cdot100K^4\). No geometric assumptions or bivalent restrictions on the expansions enter.
