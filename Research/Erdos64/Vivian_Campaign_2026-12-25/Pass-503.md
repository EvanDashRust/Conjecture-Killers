# Pass 503 — The last low-price odd-bill band is one component touching all four feet

30 December 2026 UTC. Follow [Pass 502](Pass-502.md). We close every case of the remaining low-price single-band class in which the band interior outside its four terminal feet has zero components, two or more components, or one component that misses a foot. The final proof for three-foot attachments uses an exactly constant price-four network and a complete small weighted census, not a guessed bound on their sizes. The only remaining phase-zero nonshort no-arm range below 4g is a single-band odd-bill root at g=4 or g=8, true maximum 3g, with ONE connected nonfoot component touching ALL FOUR terminal feet. The unrestricted vertex ceiling and final conjecture remain open.

## 1. The last price class and normalized data

By Pass 502, take a genuine no-proper-arm internal child slot W below the one-defect minimum N, with pure power modulus g, phase zero, h=g/2, a single R band, true maximum P=3g, and real terminal-lead prices A=B=h/2. Consequently g=4 or8. Each terminal has two real incidences (its leads) into the band, each itself covered by an actual dyadic terminal route by Pass 499. The proper arm terminology is unchanged: a real power-length route from its pole to the actual apex, missing the other pole.

Normalize the representative prices of all internal links by h. Choose one simultaneous true representative through price for every actual internal slot; the choice is arbitrary and may differ across slots. Let J be the connected interior skeleton of the band. Its two left feet X={x_0,x_1} and its two right feet Y={y_0,y_1} are distinct within each pair and are disjoint between the pairs, since a shared foot would give full terminal price h, contrary to residue zero modulo g. The normalized internal price of any actual x-y route (x in X,y in Y) is in {1,3,5}; its complete terminal price after the two real leads is in {2,4,6} units h.

For graph and census purposes the root marker is added only for the topology test. It is omitted in all actual route or cycle tests. Every root edge lies on an actual terminal route because the capped simple R skeleton is 2-connected and any edge is on a common cycle with the marker (subdivide the edges and apply the common-cycle theorem). Each internal representative price is at most five in the normalized units. A link incident with a nonfoot is at most four because any terminal path containing it uses a further internal link. The two-phase law holds on the whole band: take X phase zero and Y phase one, as all cross-foot paths have odd normalized price. Opposite-phase links have odd representative prices and same-phase links have even representative prices. All representatives lift to actual simple physical child paths in distinct private supports, with the root cap absent.

By a component below we mean a connected component of the REAL interior J after deleting its four distinct feet. Every nonempty such component sees at least three distinct feet: removing at most two would otherwise isolate it even in the local capped 3-connected skeleton. In particular it sees both sides, and at least one of the two complete foot pairs X,Y.

## 2. There cannot be two nonfoot components seeing the same complete side

Suppose two different components S,T each see both X-feet, and hence each also sees some Y-foot. For any simple x_0-to-x_1 path through S (nonempty interior in S), its price is positive even and at least two, by the phase law and its two foot links. A simple path through T from x_1 to one of its Y-contacts has positive odd price at least three (at least two links). They concatenate to a real simple cross-foot path: their respective interiors are in disjoint components and the three endpoint feet are distinct. Its price is at most five. Thus the S path has exactly price two. Interchanging S and T gives an X-to-X path of price two through T as well. These two actual private paths close a genuine dyadic cycle of physical price 4h. This contradiction is symmetric for two components both seeing the complete Y-side.

Each nonfoot component sees at least three of the four feet, hence a complete side. Therefore there can be at most TWO such components. If two exist, neither sees all four and they have opposite complete sides. Write their exact boundary sets as

    S: {x_0,x_1,y_i},       T: {y_0,y_1,x_j}.

### The two-component alternative is impossible

Use a simple x_0-to-x_1 path through S, then the cross path from x_j through T to either of its Y-contacts, orienting the same-side path to finish at x_j. The full cross price cap forces every X-to-X path through S to have price two, exactly as above. Every contact in S at x_0 or x_1 must be the same single genuine vertex w_S, adjacent to both: if distinct contacts existed for the two feet, a simple path between those vertices inside connected S gives at least three positive links from x_0 to x_1. Thus the two foot incidences through w_S have representative price one each. Any vertex of S other than w_S has no X-foot contact and can attach outside S only at the one remaining boundary foot y_i. Removing w_S and y_i in the capped 3-connected graph would separate all such remaining S sites from the other terminals/feet. So S={w_S} is a singleton. The same argument yields T={w_T} with both Y-foot incidences of price one.

The remaining incidence w_S-y_i is even by phase. Concatenate a path from either X through w_S to y_i with the Y-to-Y path through w_T to the other Y-foot (the two components are distinct). The price cap five forces the w_S-y_i representative to be two, since the other three contributions are all one. Similarly w_T-x_j has price two. Now use the two real disjoint cross-foot paths

    x_(1-j) -- w_S -- y_i,      x_j -- w_T -- y_(1-i).

Their interiors and four feet are disjoint and both internal prices are three in units h. With the literal terminal leads their full actual prices are both 4h=2g. Their union is a physical dyadic cycle of price 8h. Thus there is at most ONE nonfoot component.

This argument only compares paths through distinct components and uses actual selected child paths; it does not turn a quotient cycle into a physical cycle through a marker.

## 3. One component missing a foot: either small or a complete exact price-four side network

Suppose the sole nonempty component S touches exactly three feet. By symmetry (including the equality of the actual two end-lead prices in this class), rename so that

    boundary(S) = {x_0,x_1,y_0},

and it does not see y_1. The root capped minimum degree three requires y_1 to have at least two real interior incidences. With no other component and no y_1 contacts in S, these must be direct links among the other three feet.

We show that S has at most two vertices, or has an exact same-side network giving a small complete finite family. The price argument uses only the chosen representatives, so bounds on every alternative in an ordinary child are not presumed.

### If y_1 is joined directly to y_0

This same-phase link has positive even representative price at least two. For any actual path from an X-foot through S to y_0, append this direct link to y_1. The resulting actual simple cross path has price <=5; the first path is positive odd at least three. Thus the direct link costs exactly two and EVERY such S cross path costs exactly three.

Write U for the nonfoot vertices in S seeing X and V for the vertices seeing y_0. Both nonempty. Every distinct u in U,v in V has a unique simple skeleton path inside S consisting of one price-one link: a path with two or more internal links would make a cross route of at least four, contrary to the just-proved exact price three. Hence each such edge is a bridge. The union of these U-V paths (including a zero path at a common vertex) is a connected tree containing all contact vertices. If anything in S lies outside the tree, it attaches to at most one vertex (otherwise it bypasses a bridge), has no further foot contact, and is separated in the capped skeleton by removing its attachment, contrary to 3-connectivity. Therefore S is that tree.

Every vertex in that tree is a contact, because each path used is one link. If U intersect V has two vertices and any third site, the required opposite-type edges make a triangle of bridges. If exactly one is in the intersection, all others attach to it and are of one pure side (else a triangle). If no intersection, the complete U-V bridge graph has one side singleton (else four-cycle). In each surviving nontrivial case there is a star of pure leaves. A pure Y leaf is impossible (it has only one possible Y-foot and one tree edge, degree <3), and each pure X leaf must see both X-feet. With normalized cross price three its two foot edges are one. Two such leaves give a dyadic of price 4h. Thus every component in this case has at most two vertices.

### Otherwise y_1 is directly joined to both X-feet

Both direct prices are positive odd. Any x_0-x_1 path through S has positive even price >=2 and can be extended by either chosen opposite direct edge to y_1. Therefore both direct prices are at most three. If either is three, every X-to-X path through S has exactly price two. The same unique-contact argument as §2, then deletion of that single X-contact and y_0, forces S to be a singleton. This is already among the bounded-size cases.

The remaining possibility is that both real X-to-y_1 direct prices are one. Again every X-to-X path through S has even price at most four. It cannot have price two, since together with the two direct links via y_1 it would make a real dyadic of price 4h. Hence each such path has physical price exactly 4h.

## 4. The exact price-four network through S has finitely many actual shapes

Take the graph K on S plus the two X-feet, with all real internal links within S and from S to X. Do not include any direct x_0-x_1 link outside S. Ignore edges to y_0 for this terminal network. Every actual weighted terminal path through K has normalized price four, by the preceding comparison. K is entirely the block chain connecting its two terminals: any nonempty off-chain branch attaches at one cut vertex and has no additional X contact in K; it can see outside the network only at y_0 (S does not see y_1). Deleting its attachment and the real foot y_0 from the capped full root would isolate such a branch. This contradicts 3-connectivity. Thus the completion of K by its terminal cap is 2-connected, and every vertex and edge is retained in its actual terminal core.

The exact decomposition proof of [Pass 479](Pass-479.md) applies to **positive integer weighted** simple terminal networks as well: assign the actual fixed representative prices to their real links. In a hypothetical rigid node the interior-weight congruence theorem in the integers would require an internal positive weight to have doubled weight zero, impossible. Thus K is a genuine weighted series/parallel network of common terminal price four. Any parallel part of normalized price 1,2,4 would have two internally disjoint complete alternatives of that same price, closing a true physical dyadic (twice that power times h). The only possible parallel price is three. Two such parts in series exceed four, and one cannot nest strictly inside another of price three because the reduced series-parallel decomposition has positive outer flanks or merges adjacent parallel nodes. Hence the structure is exactly one of the following:

* a simple weighted series path of price four, or
* one parallel component of price three with a single real normalized-unit flank at one end.

In the latter, each parallel alternative itself is a simple weighted path of price three. Its ordered link-price list is one of

    [3], [1,2], [2,1], [1,1,1].

There is at most one direct [3] link by simplicity of the actual skeleton. Every interior vertex of any of these paths, other than a parallel junction, has exactly two incidences within K and must see y_0 to attain logical degree three. It has no other port option outside K. On any complete x_0-x_1 route of price four, let t in {1,2,3} be its normalized physical coordinate. A direct incidence from this vertex to y_0 must have positive representative price u with

    t+u and (4-t)+u both odd and <=5,

using the two independent actual prefixes/suffixes as cross-foot paths. Thus for t=1 or 3 the only possible u is 2; for t=2, u is 1 or 3. A parallel junction at t=1 or3 may have no y_0 edge (its degree in K can be full); if it has one, that price is again two.

A branch type comprises its ordered list of one of the above compositions of three and these y_0 edge prices at its actual internal vertices. No two alternatives of the same type with a nonempty interior can occur. At any fixed internal position, its two costs to the parallel poles are one and two in some order (length three). If its y_0 edge costs two, use the pole at distance two to get price four to y_0. If its y_0 edge costs one or three, use the pole at distance one to get price two or four. In two branches of the same type these paths from the chosen parallel pole to y_0 have equal power price, and private real interiors in the two branches. They close a real dyadic cycle of physical length twice that power times h. This proves the finite branch multiplicity without a bound on the physical restorer groups. The single direct branch case was already bounded by simple skeleton geometry.

We have a complete finite list of possibilities for K: all ordered compositions of four when it is a path, or the position of the single unit flank and any subset of the finitely many possible parallel branch types with at least two alternatives. The sole possible outside S boundary edges are to y_0, whose representative options were accounted for above. A direct foot edge not in K (including a possible x_0-x_1 edge) is added independently in the final enumeration, not silently included in the constant network.

## 5. The finite necessary-condition census of the missing-foot class

The [standalone controls](Pass-503-controls.js) enumerate precisely these cases. The unit of calculation is h/2, so internal normalized prices are multiplied by two and each literal terminal lead has scaled weight one. Actual complete terminal route prices must be 4,8,12 in these units; any real simple cycle of scaled price a power of two at least four is forbidden. The cap exists only in degree and connectivity tests.

First include the empty-component graph on four feet. Enumerate all possible one-vertex and two-vertex components meeting precisely the three feet {x_0,x_1,y_0}, with phases, incidence subsets and representative prices: for a nonfoot incident edge normalized prices are 1,3 across phases and 2,4 within one phase, since its containing cross path must use at least one further internal link. Each singleton needs three port incidences and each vertex of the pair needs at least two, with all three feet seen. The edge joining the pair has the corresponding phase-compatible representative in 1..4. This list covers the small component branches of §3.

Next enumerate every weighted composition of four with at least one internal vertex, adding its necessary y_0 edges using exactly the coordinate rule. Enumerate either placement of the one unit flank for a price-three parallel component. For its branch types enumerate all four compositions of three and all allowed y_0 incidence prices at their actual coordinates. Take every subset of distinct types of size at least two; their real internal vertices are all distinct. Include or omit the junction's optional y_0 incidence of price two. This is complete by §4's no-duplicate argument, not by a chosen bound on the number of parallel alternatives.

For each constructed base component (or the empty component), independently include or omit each direct foot link. Across opposite phases its representative may be 1,3,5 in normalized units, and on the same phase 2 or4. At each edge insertion reject if an actual simple cycle of dyadic total has appeared: enumerate all simple paths between the new edge's endpoints in the old graph. Also reject any actual a-b route of price other than 4,8,12 in the scaled convention by complete traversal. Those are monotone partial-graph rejections because later edges cannot remove such a path or cycle. On each surviving completed graph check capped minimum degree at least three, capped 3-connectivity, and the Pass 499 necessary condition of dyadic terminal paths covering all four real terminal incidences (if degree/connectivity still hold).

The complete count is:

    constructed bases: 1680
    bases rejected during path/cycle check: 1655
    direct-edge recursion nodes: 674
    completed path/cycle-surviving graphs: 222
    failing capped minimum logical degree: 222
    admissible graphs: 0

Thus there is no genuine odd-bill no-arm slot in this range with no component or one component missing a foot. Two or more components were excluded analytically in §2. Any genuine slot would have yielded one of these necessary-condition weighted simple skeletons after fixing an arbitrary true representative on each actual internal link. This is a complete census of the stated structural class, not of arbitrary graphs up to a guessed vertex number.

## 6. Updated residual

For nonshort actual internal rigid-band links with neither pole supplying a proper power arm:

* either the true maximum P>=4g, in the phase-zero pure-power residual of earlier passes;
* or P=3g, g=4 or8, the root has one interior band, the two end-lead prices are both h/2, the four feet are distinct, and the actual nonfoot interior is ONE connected component touching ALL FOUR feet.

The remaining component genuinely touches both complete foot pairs and may have a different two-terminal core structure from the three-foot case. The deletion of one cut site and one outside foot used in §4 would now leave a second outside foot, so it cannot be silently reused. We have not proved it has bounded order by the above branch argument. It remains the target for closing the entire first odd-bill higher-price range. Literal two-edge links still require their separate analysis. No global vertex ceiling or solution is claimed.

[Complete finite controls](Pass-503-controls.js), [receipt](Pass-503-controls.txt). The census is independently executed and its necessary-condition reduction is written above; the inherited comparisons and the complete graph-level proof have not been Lean-formalized.
