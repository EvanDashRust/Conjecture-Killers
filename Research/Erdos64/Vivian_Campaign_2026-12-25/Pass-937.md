# Pass 937 — Leviathan: absolute size of every short-link cluster of extended physical bases

Pass936 gave an almost empty connector matrix through price twenty for the actual twelve-site extended bases. That finite hole pattern in fact gives an **absolute ceiling on the number of bases in each connected cluster of real short links**, even if the initial short paths are not assumed to have disjoint interiors. We obtain maximum cluster degree six, diameter at most 127, and the explicit (large) order cap
```
                     K_link = 1 + 6 sum_{j=0}^{126} 5^j .
```
This is a genuine graph-independent ceiling for this auxiliary actual incidence graph, not yet the requested ceiling for arbitrary maximal series classes. Long connectors between different clusters remain possible. The proof uses only the established literal bases and their real spare routes, not the narrow-region bound or any uniform signed exponent.

## 1. The actual short-link graph and its extended finite matrix

Use the twelve-site bases of Pass934/936 in the original H, disjoint, with the real hub price options 3,6,12. Define J on the actual base indices: draw an edge between two different bases if there exists a simple connector of length <=20 whose endpoints are available contact roots of the two bases and whose interior avoids **all** bases and both hubs. Each edge is a statement about an actual path. If there are fewer than thirty bases the claimed order bound is trivial; otherwise the same spare selection as Pass936 allows the closure test through connector length 26 (a path of length at most 26 meets at most 27 distinct bases; exclude its two endpoint indices too).

Use exactly the full literal root-to-hub menus computed in Pass936, and same-hub sums or opposite-hub sums plus one spare price 3,6,12. The exact short matrix for d<=20 says that the only edge types are
```
p-p or c-c, length 13;
a2-a3 or a5-a6, length 8 (either orientation).
```
For the proof below only four extra finite conditions are needed:
* between p,p or c,c there is no price through 26 except 13; between p,c there is no price through 24;
* between any of the a-roots a2,a3,a5,a6 and a p/c root there is no price through 19;
* between two of those a-roots there is no price through 14 except the complementary pairs a2,a3 and a5,a6 at eight; in particular a repeated a-type has no price through sixteen.

They follow by exactly the same finite integer sum test, extended through 26. In each use a real untouched spare supplies the chosen reserve, and the endpoint-cell path portions avoid the connector. These are restrictions on actual physical connector prices.

## 2. Maximum degree six

For each neighbor of a fixed actual cell select one root and one realizing connector, choosing a shortest connector for its specified endpoint roots. Shortestness here is in the common complement of all base sites and hubs, with the two endpoint roots restored; by the allowed matrix its length remains eight or thirteen. Only six roots p,c,a2,a3,a5,a6 are possible.

Two selected connectors from the same actual root to different cells cannot coexist. Their lengths are the same (thirteen if the root is p/c, eight if it is an a-root), and their two target roots have the same type. If they meet at an internal vertex z, the distances to z along these two paths from their common initial root are equal: a shorter prefix would splice with the other suffix and after loop erasure give a strictly shorter proper connector between those specified endpoints. Choose the last shared vertex by this common prefix distance. Their remaining tails are internally disjoint and join the two outer roots in an actual path of even price. At thirteen the price is at most 24, at eight it is at most 14. Neither is permitted between those same-type endpoints by §1. If the two paths do not otherwise meet, concatenate them at the central root, producing real price 26 or 16, excluded by the corresponding extended table. The connector between the outer bases may use the central base root internally; the exterior closure test only needs the two endpoint bases and hubs to be avoided internally, which holds. Hence there is at most one neighbor using each root, and deg(J)<=6.

## 3. Geodesics in J lift to physically compatible link chains

Two chosen links on disjoint endpoint index pairs are internally disjoint. If they met, choose the nearer endpoint along each link to a meeting site and erase loops in the concatenation. For two thirteen-links the resulting price is at most twelve, impossible. For one eight- and one thirteen-link it is at most ten, impossible for mixed a versus p/c types. For two eight-links it is at most eight. The only possible price here would be exactly eight with complementary outer types, requiring the meeting site to be the midpoint of BOTH links. Then use the other endpoint on one of the links: among the four possible cross endpoint pairs at least one is not a permitted complementary pair (if the links use the same complementary types choose equal types; if different pairs, all cross pairs are prohibited). This gives an actual connector of price at most eight contrary to the table. The flanks are off bases/hubs, so all these are real simple connectors after loop erasure.

Now take consecutive edges of a shortest path in J, between A,B and B,C. If their chosen connectors intersect in their interiors, concatenate the two flanks toward A,C. The resulting actual connector avoids all bases internally and hubs. For two eight-links its price is at most fourteen, and the only allowed value is eight. For mixed types its price is at most nineteen but none is allowed. For two thirteen-links it is at most twenty-four, and the only allowed value is thirteen (same p/c type). Thus any possible overlap produces a genuine edge A-C of J. This contradicts shortestness of the path in J. The connectors on the whole shortest path are therefore pairwise internally vertex-disjoint, including nonconsecutive and consecutive pairs. This establishes the physical compatibility rather than assuming it.

## 4. A long compatible geodesic forces a genuine dyadic by a prefix interval argument

At each middle base of a simple J geodesic, its two actual connector roots are distinct, by §2 (their outside target indices differ). For every pair of distinct roots among p,c,a2,a3,a5,a6 the literal twelve-site graph has a simple internal-path menu containing two consecutive integers a,a+1 with 2<=a<=9. This is a finite calculation on the indicated 12-site graph; the fifteen menus are in the deterministic control. It allows us to choose independent unit changes across every visited middle base, since the connectors are physically compatible and visit the disjoint bases in order. Extra chords do not erase any of these paths.

For a prefix of r links, close its whole actual transit with paths from the two end roots to the common true hub s. Those paths use only their own endpoint bases, so are disjoint from all internal transits; each has a literal minimum in [2,6]. The actual cycle prices for this prefix contain an entire integer interval
```
                      [ A_r, A_r+r-1 ].
```
Here A_r is the sum of the r actual link prices (8 or 13), the r-1 chosen lower internal prices (each between 2 and 9), and the two real endpoint-to-s prices. These cycles for different prefixes are tested one at a time, not assumed disjoint. Take each prefix's endpoint-to-s route at its literal minimum. When extending a prefix by one link,
```
 A_1 <= 25,    6 <= A_(r+1)-A_r <= 26,
 A_r >= 10r+2 .
```
Indeed extension adds one link and one internal lower price, and changes only the last end-to-hub price by at most four. For r>=26, successive actual intervals overlap or touch: next lower endpoint <=A_r+26 <= A_r+r. If there were 128 links on the geodesic, their intervals for r=26..128 would consequently include every integer from A_26 to A_128+127. The lower endpoint is at most 25+25*26=675, and the upper is at least 1282+127=1409, greater than twice 675. This union therefore contains a power of two; one actual prefix interval attains it. Contradiction to H.

No geodesic of J has 128 edges. With degree at most six, every component has at most K_link vertices by the usual breadth-first degree count (one root, at most six first-layer neighbors and then a factor at most five for each next layer, through distance 127). All constants are explicit. This proof does not assume that paths through different cell pairs are jointly installable in an arbitrary cycle; shortest paths in the short-link graph supply exactly the required disjointness.

## 5. What this does and does not close

The enormous augmented bank must now disperse among bounded-cardinality clusters of actual links of price <=20. A huge cluster of intersecting low-cost connectors cannot evade the restriction by postulating overlapping interiors. This is an absolute quantitative obstruction on that genuine geometric resource. It is not a bound on the whole bank: two clusters may be connected by a long proper connector, and no assertion here forces them to lie in one cluster. The grown degree-repair closures of Pass935 can have new roots not covered by this literal short-link matrix. To move the actual series-class ceiling, the remaining large separation or those new roots need a further minimum-order argument. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass937.js) and [receipt](check_pass937.txt) verify the extended finite price tests, the fifteen unit menus, the overlap case tables and exact prefix interval arithmetic. They do not search for a true global counterexample.
