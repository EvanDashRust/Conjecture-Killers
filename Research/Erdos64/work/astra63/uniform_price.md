# Uniform subdivisions after stronger short-cycle exclusions

**Finite results.** Call a simple graph with minimum degree at least two and at most one bivalent a donor. I also specify the results when a second bivalent is allowed, called the two-defect version. A price L model replaces each edge of a nonempty donor by a path of exactly L edges in the host. Interiors must be private and avoid all donor sites. In a cubic host all donor degrees are two or three.

* For **any fixed cutoff**, there are 3-connected simple cubic graphs with no dyadic cycle through that cutoff and **no price-two or price-four model**, even with two donor defects. Thus no finite strengthening of short dyadic exclusions forces either of those two uniform projections.
* For the same constructions using the 15-vertex piece, price eight is available for **every assignment** of the ports. In fact any prescribed finite list of multiples of eight can be offered simultaneously in the negative examples, with a separate physical model for each. The hosts have larger dyadics.
* The [370- and 8556-vertex constructions in §§4.1 and 5.1 of *Squares in cubic bases and three restricted minima for avoiding power-of-two cycles*](https://hexagonmath.org/pdf/2612.08077v1) have the following **complete profiles at the powers of two above one**. The negative tests for two and four also hold on every finite cover of their marked bases. The positive entries in the table use connected cubic donors. The size column is for at most one defect.

| Host | Forbidden physical lengths checked | No model | Prices and corresponding donor orders | First higher price impossible by size |
|---|---|---|---|---|
| 370 | 4, 8, 16, 32 | 2, 4 | 8 → 18, 16 → 8, 32 → 4 | 64 |
| 8556 | 4, 8, 16, 32, 64 | 2, 4 | 8 → 620, 16 → 186, 32 → 62, 64 through 1024 at each power → 4 | 2048 |

With **two** defects permitted the only change in the feasible prices is a positive price-64 model in the 370-site host. It has a \(K_4\) minus one edge as donor and occupies 319 sites. In both hosts the minimum possible bivalent count at each of prices two and four is **exactly three**. The upper witnesses are triangles subdivided onto physical 6- and 12-cycles inside F.

Only the gadget and marking data are used from that paper. No optimality or enumeration claim there is needed. The [checker](check_uniform_price.py) reconstructs the two labelled graphs and checks all the negative and positive tests using the [route data](uniform_routes.json). See the [receipt](check_uniform_price.txt).

The [earlier uniform obstruction](uniform_obstruction.md) ruled out all higher uniform powers on one 42-site control containing a 16-cycle. The present controls show precisely the different behavior of these constructions beyond that cutoff. I have no simultaneous exclusion of all prices on a host avoiding 16 as well.

## Physical pieces

Use a simple cubic base, replacing each site by a disjoint three-port piece. Each base edge joins the assigned ports by one seam. At a seven-vertex piece H on \(0,\ldots,6\) use the edges
\[
                   13,\ 34,\ 42,\ 51,\ 26,\ 35,\ 50,\ 06,\ 64
\]
and ports \(0,1,2\). At F keep two H copies, the second shifted by seven, add vertex 14 and edges \(1\text{–}8,\ 2\text{–}14,\ 9\text{–}14\), and use ports \(14,7,0\) in that order. The first port in the list is the short port. The other two are long ports. In particular the short port of F is vertex 14.

Direct enumeration within a piece gives no dyadic cycles, and the following internal lengths including one seam.

| Piece | Turn using the short port | Long-to-long turn |
|---|---:|---:|
| H | 3 through 7 | 4 through 7 |
| F | 4 through 15 | 6 through 15 |

A crossing simple cycle uses zero or two seams at each piece by parity, hence gives a simple base cycle. Choices of the indicated internal prices on such a cycle are independent. In particular any such expansion of a base of girth g has no external cycle below \(3g\), or below \(4g\) with only F.

The caps formed by joining one fresh vertex to the three ports are simple 3-connected by the deletion tests. Substitution at a trivalent site preserves 3-connectivity. If two deletions are on one side, every surviving component there has a surviving contact to the intact side, by connectivity with its old joining site restored. With one deletion on each side both sides remain connected and some seam survives.

## The exact negative test

A directed label at a socket describes a single incidence read from that end. Label 0 is unused. For \(L=2,4\), opposite labels across an edge exchange 1 and 2, and exchange 3 and 4 when present. Permute the entries independently at every vertex of the following lists.

| Role | Price two | Price four |
|---|---|---|
| Unused | 000 | 000 |
| Cubic donor site | 111 | 111 |
| Bivalent donor site, cost one | 110 | 110 |
| Internal next to a branch | 220 | 230 |
| Midpoint at price four | | 440 |

The labels arise by walking from both ends to the midpoint of each model edge. Conversely a compatible assignment containing a branch gives paths of the correct length by following the labels. Each internal site has degree two in the selected graph, and the local rules force progress to branches. The only remaining simplicity issues would be a loop of price L or two edges of combined price \(2L\). At two a loop would need a repeated physical edge. The other issues are excluded by absence of squares and octagons. These are the same roles as in the [earlier transfer](uniform_obstruction.md). For the negative tests only necessity is needed.

The function `rows` assigns the three incidences of each physical vertex, checking opposite labels when both endpoints have been assigned. Its output key is the three outward port labels with a flag for any donor site inside. The value is the minimum cost through two, charging each 110 once, including when both losses occur inside one piece. The complete key counts are

| Price | H, cost at most one | F, cost at most one | H, cost at most two | F, cost at most two |
|---|---:|---:|---:|---:|
| 2 | 12 | 6 | 24 | 22 |
| 4 | 54 | 69 | 66 | 107 |

For both pieces and both prices a 000 boundary cannot contain a branch even at cost two. Nonzero words of cost at most one use at least two seams. For F without a defect the only price-two word is 000. At four the complete cost-zero list is
\[
                        000,\ 113,\ 114,\ 122,\ 131,\ 141 .
\]

### All F with a short-port matching

First allow at most one defect. Suppose the short ports face one another on a perfect matching of the base. At price two only the possibly exceptional piece could be active. Every neighboring ordinary piece forces the incident seam to be unused, and 000 with a branch is unavailable.

At price four lifting a nonzero ordinary word requires label 1 at the short port, hence 2 at its matched neighbor. The neighbor must be the exceptional piece. Thus there is at most one nonzero ordinary piece. However, every such word requires all three seams, which reach distinct sites. Consequently there is no nonzero ordinary piece, and again any exceptional piece would have to use 000. This proves the price-four exclusion.

More generally in an all-F expansion of a connected base with no cutvertex a price-four model would force every piece active. Indeed outside the exceptional site any active word spreads along every edge, and an isolated exceptional word cannot realize a model. Hence two disjoint mutually short edges already suffice for exclusion.

There is also a count away from that matching condition. Let Z be the number of base vertices to which **no** short port points and n the base order, still assuming a connected base with no cutvertex. A price-four model implies
\[
                              n\le 3Z+4 .
\]
Use b for the number of ordinary active words other than 122. None of those b can receive an ordinary short edge, since it has no label 2. At most one can receive the exceptional short edge. Use the minimum-cost realization of each outward word, since its boundary is all that is required elsewhere and a nonzero ordinary F word contains a branch. With an exception let \(\delta\) be the number of its 1 labels minus the number of its 2 labels. Counting 1 against 2 globally gives \(n=3b+1+\delta\). The cost-one table with all three entries nonzero gives \(\delta\le1\), and \(\delta\le0\) if its first label is not 1. Thus either \(b\le Z\) or \(b=Z+1\) with the exceptional short edge incident to such a word, forcing its label to differ from 1. This proves the bound. Without an exception \(n=3b\) and \(b\le Z\).

### All H with a short-port matching

With at most one defect the same two prices can be obstructed using H alone. At two the ordinary active words 112 and 121 have the same matched-port obstruction. At four charge labels 1,2,3,4 respectively
\[
       (0,0,1,-1)\quad\text{on short ports},\qquad
       (3,-3,1,-1)\quad\text{on long ports}.
\]
Charge 0 nothing. The sum over the whole base is zero by cancellation on matched and unmatched seams. Every ordinary nonzero word has charge at most \(-1\), and every exceptional word at most 5, checked by `homogeneous`. Thus at most six sites use any seam. Each ordinary nonzero word uses at least two. Some active component must contain a cycle, since a nontrivial tree has at least two leaves and there is at most one exception. Girth at least seven rules this out. No assumption that an exceptional word has three nonzero labels is needed here.

### Two defects on matched bases

The same conclusions hold at both prices for either homogeneous piece if the base has girth at least thirteen and **two** donor defects are permitted. At two for H and four for F, every active ordinary vertex must be matched to one carrying a defect, so at most four base vertices are active. At two for F there are no active ordinary vertices at all. At four for H a piece costing two has charge at most six. Thus the total positive charge is at most ten, allowing at most ten active ordinary and two other vertices. In every case the active subgraph has at most twelve vertices. It has at most one vertex of degree one, since such a word costs two. A nonempty selection of seams therefore forces a cycle, impossible by girth. The zero boundary with a branch was excluded separately.

## Why price eight is different

A tripod consists of a center and three simple paths from it to the three ports meeting only at the center. The following F tripods are enough. In a row either of the last two distances can be five by reflection interchanging the H copies.

| Distances to the ordered ports | To 14 | To 7 | To 0 |
|---|---|---|---|
| 2,2,5 | 11–9–14 | 11–13–7 | 11–10–8–1–5–0 |
| 5,2,5 | 8–10–11–13–9–14 | 8–12–7 | 8–1–3–4–6–0 |

Make a graph on all port incidences of the base. Join the ends of each seam and join the two long ports at each vertex. These are two matchings. Components are paths or even cycles, so assign distances 2 and 5 with opposite choices on adjacent incidences. Each site has an allowed tripod, independent of its short-port distance. Across every seam the price between centers is \(2+1+5=8\). This gives a genuine subdivision of the entire base **for every orientation of the F pieces**.

This last argument also works if the seam incidences on the pieces are only partially paired. Color the graph of incidences as before and omit the tripod arms to unpaired sockets. Any seam joining two sockets on one piece produces a physical octagon by the two arms and the seam. Two parallel seams between different pieces give a physical 16-cycle by using two arms at each center. Thus in an 8- and 16-cycle-free graph the quotient of such an F bank is simple. If at most two sockets are missing, the quotient has minimum degree two with at most two bivalents, except possibly for a single leaf. In that case deleting the leaf leaves a nonempty graph with just one bivalent. Consequently a nonempty such bank with at most two missing sockets permits a strictly smaller uniform comparison at the two-defect order minimum. The eight-edge representation is literal in either case.

There is a useful lifting rule for H alone. Suppose the base has a perfect matching carrying the short ports, and contains a uniform price-two model of a logical graph of maximum degree at most three and minimum degree at least two. It can have arbitrarily many bivalents for this rule. Then the H expansion has a price-eight model of that graph.

At each branch use an H tripod with the short arm of length two, one chosen long arm of length one and the other of length two. Both options are checked. Each logical edge crosses two seams and one host relay between its branch pieces. A relay turning short-to-long can supply any price from 3 through 7 including one seam. The required price is seven minus the two branch-arm lengths, hence between 3 and 5. A long-to-long relay has minimum four and needs one branch-arm length one. Both its adjacent branch sockets are long by the matching convention. The graph of just these demands on the logical vertices has maximum degree two. Orient each path or cycle with outdegree at most one, and give that outgoing incidence the available length one. At an unused opportunity choose arbitrarily. The relays thus all succeed. Unused arms at logical bivalents can be dropped.

Consequently a uniform base model at any even length \(2r\) can be used in the H rule to give length \(8r\), by treating each alternate interior site as a temporary bivalent branch and then concatenating. In the all-F rule any price r in the base becomes \(8r\).


## Arbitrary fixed cutoffs and simultaneous higher prices

Here are details giving actual 3-connected examples, with neither a conjectural graph nor a finite-order lower-bound search as input. For any prescribed finite list of positive integers r and any fixed dyadic cutoff, a single F expansion as above has all the corresponding price-\(8r\) models, fails at two and four, and avoids all dyadics through the cutoff. The same is true of H expansions. Individual models may overlap.

First take a common finite cubic cover for a list of connected cubic graphs whose edges have been properly colored with three colors. For each graph and each color take the permutation of the vertices exchanging the endpoints of the corresponding matching. Also take the finite ball of reduced words of length at most g in three involutive letters. Each letter appends with cancellation and fixes a word when the step would leave the ball. These too are involutions. Use the group generated by the three tuples of permutations over all the coordinates, and its undirected Cayley graph on those three generators. A reduced word of length at most g moves the empty word in the last coordinate, so the graph is simple cubic of girth greater than g for \(g\ge3\). With right actions, following each tuple from a fixed vertex of the corresponding input gives a locally bijective color-preserving projection onto that input.

The connected cubic Cayley graph is 3-connected. For clarity, in a vertex-transitive connected graph take a smallest minimum-cut shore. Distinct translates are disjoint, since if they overlap the two differences are smaller minimum shores by the edge-boundary inequality for set differences. The translates partition the vertices. Each vertex in a part of order s has the same number t of edges leaving the part, so its degree is at most \(s-1+t\le st\), the cut size. Thus in our case the graph is 3-edge-connected. A cutvertex would require three edges to each side. A separating pair would require exactly three edges to each of two sides, and moving a member of the pair with two contacts to a side into that side gives a cut of at most two edges. This proves the claim.

A subdivision pulls back under a covering map to a subdivision of a cover of its logical graph. The paths lift uniquely from every chosen preimage of their starting vertex. Interiors remain disjoint by unique lifting in both directions. When the logical graph is simple cubic so is each component of its lifted cover.

For \(p\ge2\) take two copies of the uniform price-p subdivision of \(K_4\) and join each internal vertex of a subdivided edge to its counterpart in the other copy. This gives a connected simple cubic graph properly colorable on the edges. For even p it is bipartite by using opposite colorings of the two copies, so repeated perfect matchings work by Hall. For odd p, start with a proper edge coloring of \(K_4\) and alternate the edge's old color and one other color on its subdivision in each copy, using the same prescription twice. Both endpoints see the old color. The new matching uses the missing color at each internal site.

For F use those graphs with \(p=r\) whenever \(r\ge2\); for \(r=1\) the whole common base already works. For H use \(p=2r\) for each r. Take g at least thirteen and large enough for the chosen cutoff. The common color-one matching gives the short ports. The preceding lifts and tripod arguments prove the claims.

One can also make the price-four result genuinely orientation-sensitive on the **same** arbitrarily high-girth bases. Include \(K_{3,3}\) among the graphs being covered. Write it as a four-cycle on \(0,1,2,3\) with vertices 4,5 joined together and respectively joined to \(0,2\) and \(1,3\). Point the four-cycle short ports in cyclic order, using 122 at each such F. At 4 and 5 take the ports in orders \(0,2,5\) and \(1,3,4\), using 113 and 114. This passes every incidence test with nonzero branch flags. It pulls back to the common cover with this second choice of short ports, giving a price-four model. The matching choice still forbids it.

All these expanded examples have larger powers. For F the intervals along any base cycle already reach at least twice their minimum. For H choose a uniform even edge set in the bridgeless cubic base. Each edge is used with probability one half by toggling a cycle through it, so the three nonzero pairs at a vertex each have probability one quarter. The expected number of long turns is one third the expected number of used sites. Since even sets split into vertex-disjoint cycles, some cycle has long-turn fraction at most one third. On it the price interval also reaches at least twice its minimum.

## The two marked controls

The function `base370` uses the 30-cycle and fifteen additional edges of the Tutte–Coxeter description in §4 of [the source](https://hexagonmath.org/pdf/2612.08077v1). The function `periodic` uses the twenty orbit labels and thirty shifts from §5, with the physical sites numbered \(v+20j\). In each list put the named short neighbor first, retaining the generation order for the other two. Reflecting the piece only interchanges equivalent long ports.

The checker verifies connectivity under every pair of deletions in the base, reducing the first deletion modulo the translation symmetry in the periodic case. It generates the entire physical graph. For each exterior seam up to translation, delete the seam for a breadth-first search from one end to the other. Adding one gives the minimum cycle through it. The least exterior lengths are 33 and 65. The internal tests complete the claimed physical exclusions. For each graph a short exterior cycle gives a simple base cycle whose price interval includes the next power, respectively 64 or 128. The checker constructs that longer cycle and verifies every edge and all vertex identities.

### Negative certificates for two and four

Each labelled base is used as a set of types. For 8556 take the twenty types before the 31-fold lift. First allocate one unit of cost to any one type. Next allocate two units in all ways, including twice to the same type. There are 465 two-unit allocations for thirty types and 210 for twenty. At each type allow all words costing at most its allocation. This permits every copy of an exceptional type to use the entire type allowance. Thus the test contains all choices with at most the stated number of defects, without requiring any periodicity of an actual model.

In parallel rounds discard a word if some incident edge has no compatible opposite label left at the specified neighboring type. Any model on any marked lift survives each round at every site by induction. In each case the stable sets are all \(\{000\}\). At price four the allowance of one takes at most six rounds and two takes at most seven. At price two both take at most two rounds. The local flag calculation excludes hidden branches. This proves the negative claims even for nonperiodic models on marked lifts.

### Physical certificates for all feasible higher powers

A complete list of finite choices is in `uniform_routes.json`. The verification of positive cases uses physical paths directly.

* For the 370 control at 8 and 16 and the 8556 control at 8, 16 and 32, a row of three integers is given per type. At price L a positive odd label i encodes distance \((i-1)/2\), and a positive even label i encodes distance \(L-i/2\). Three nonzero entries prescribe a tripod at these distances. For two positive entries of distances d,e take an internal traversal of length \(d+e-L\). A zero triple is empty. The checker searches simple physical paths to realize each requested local configuration and inserts one seam at every nonzero contact. These label conventions only specify witnesses. The verification does not assume they suffice for simplicity.
* For the other prices in the table the certificate is a subdivision of \(K_4\) on the **base**. Use arm lengths \(2,1,2\) at each H branch and \(2,2,5\) at each F branch. On each of the six prescribed paths subtract the two corresponding arm lengths and all its seams from L. Realize the balance with the actual internal path menus at the intermediate sites. Each menu is an interval, so one can start at the minima and increase in order up to the required sum.
* At prices 512 and 1024 the six paths are encoded by cutting two gaps from a Hamilton cycle in the 620-site base. Follow the given twenty-label order repeatedly from site 0. The checker verifies that the resulting physical list contains all 620 distinct sites and closes. Rotate by the recorded offset. The other three numbers x,r,s designate omitted stretches \(0\to x\) and \(r\to s\). Join the four free ends by their noncycle edges to four distinct branch sites. Split the two retained segments at these branches. The checker verifies the six endpoint pairs, all actual adjacencies, and disjointness before choosing the physical prices.
* For the two-defect case at price 64 in the smaller graph, the three paths in the JSON entry named `theta` link base sites 20 and 6. Use the same tripods and interpolation to obtain physical paths of lengths 128,128,64 with disjoint interiors. Designate the midpoints of the first two paths as the two bivalent logical sites.

For **every** positive case, the verifier finally walks the selected physical edges from each degree-three site through degree-two sites to the next branch, treating the two midpoint marks as branches when specified. It checks distinctness, private interiors, length exactly L, no loops, no repeated logical pair, the prescribed degrees, and that all selected edges have been accounted for. In all cases the donor is connected. For each positive model it also finds a logical dyadic cycle and follows its actual paths, checking every physical edge and vertex distinctness again. In particular price eight lifts an 8-cycle to 64 on the smaller host and a 16-cycle to 128 on the larger host.

To check the size cutoff, first permit at most one defect. A simple donor has at least four vertices since a triangle would require three bivalents. At order four parity forces all four degrees three in a subcubic model. Thus every donor here has at least six edges and every price L model uses at least \(4+6(L-1)=6L-2\) sites. The next prices 64 and 2048 fail this test in their respective hosts. Allowing two defects gives the lower bound \(4+5(L-1)=5L-1\), excluding 128 and above in the 370 graph and 2048 and above in the larger one.

## Reproduction and scope

~~~sh
python -B check_uniform_price.py
~~~

Run with assertions on and the JSON file beside the checker. Only standard Python is required. These are finite mathematical and computational checks. The two examples test the limits of small uniform prices and supply positive alternatives at every feasible higher power. Neither the existence of such higher-price models in arbitrary least graphs nor a global dyadic-free counterexample follows.
