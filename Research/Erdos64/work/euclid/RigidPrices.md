# Few terminal prices in a rigid piece with clean bivalents

2 January 2027 UTC. This is the rigid step of [CleanPrices](CleanPrices.md). Two external inputs are used, the edge-covering theorem of Locke for a simple 3-connected graph and the clean-strands lemma of Astra. The latter is a finite written argument. No asymptotic rank or order comparison enters the step.

## 1. Data and bound

A network has two distinct ports, is finite and simple, and is 2-connected after adding a closing edge if needed. Also allow a single edge. In a **clean** network there are no cycles of length four or eight, and no two distinct bivalent sites other than the ports are joined by a simple path of length two or six. Each of these conditions is imposed on actual paths before adding any formal edge. Use [clean strands](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/clean_strands.md) in this form. If d exceptional interior bivalents are allowed to violate the last condition, a network with constant terminal price has order plus size at most \(3000(d+1)\). With d zero it is a single path of at most three edges.

Let R be a simple 3-connected graph with a distinguished edge e between x and y. Expand the edges other than e by private two-terminal networks, using the corresponding ends, with all open parts pairwise disjoint, disjoint from the skeleton sites and with no further edges. Single edges are allowed. Suppose the result F is clean, with ports x,y. Write m for its longest x,y price, and assume it has at most k different prices. Use \(K=k+2\).

Optionally suppress one entire child link f by deleting that edge of R with its expansion interior. In either case assume

* every remaining child maximum is at most B, \(B\ge1\),
* the remaining longest price u satisfies \(u\ge m/2\).

Then
\[
                    u\le 10^{70}K^{50}(B+1).                  \tag{1}
\]

The loss at the two ends of f will be charged explicitly. Cleanliness of new bivalents created there is never required.

## 2. A weighted length bound and a cost rule

Assign e weight zero. Assign each other edge its maximum physical price in the **original** F, including f if present. Every circle of R costs at most \(2m\). If it uses e, delete e to see the bound m. Otherwise approach the circle from x,y by two disjoint links to different sites, allowing trivial approaches. Neither link can use e since both x and y are starts. Either circle arc then gives an x,y path by itself. Expanding at the maxima costs at most m for each. By [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363), ten cycles in R can cover each edge of any one specified simple path at least four times. Consequently every simple skeleton path costs at most \(5m\), with the weights just given. See also [Astra's covering audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/packing_audit.md). The cover is taken **before** either edge omission and is never physically lifted with the formal edge.

In the remaining graph take a longest x,y path P. It uses whole links at their maxima. Call the skeleton vertices on it anchors and use their actual edge coordinates along P. Every P link means an ear between different anchors, otherwise off P, in the remaining graph. We will only need chords of the anchor path, with their actual expansions, and ears through individual components Z of the remaining skeleton off all anchors, with their actual expansions. Read a link through Z as using one or more sites of Z, traversing the selected links inside Z and the two incidents to P, never another anchor. Call the latter the Z passages. In particular a direct chord is separate from every Z.

For a P link of span l and physical price t its saving \(l-t\) is in the set \(\mathcal D\) of all savings from u in this same remaining graph. These are nonnegative and \(|\mathcal D|\le k\). At a fixed pair of contacts **all** Z prices occur by substitution. A single Z has at most \(k+1\) contacts. Indeed join all its contacts as pendant leaves to a tree inside the expansion. If \(a<b<c\) are three in P order, the saving on ac is the sum of the other two plus twice the strictly positive middle branch of their tree. Thus the first leaf gives strictly increasing savings to all the others.

For two links with disjoint open interiors and endpoints \(a<c<b<d\), the ordinary reversal has saving
\[
                              D_1+D_2-2(b-c)                    \tag{2}
\]
when the links join a to b and c to d and have respective savings \(D_1,D_2\). This is one actual x,y path. In particular the displayed integer is in \(\mathcal D\).

## 3. Short positive savings

Put \(r=\lfloor u/(10^6 K^5)\rfloor\). If \(r\le 2B+10^9K^4\), (1) follows at once. Hence assume the reverse inequality. Call a coordinate bad if it lies within r of either tip of any P link of price at most \(2r\) and **positive** saving. There are at most
\[
                                  50r K^5                      \tag{3}
\]
bad integer sites on P.

To prove this, for each Z list the pairs admitting such a choice, taking just one physical link per pair. For each chord admitting one keep a single choice. Put the jth entries of these lists together, using the chord singleton as its own list. There are at most \(K^2\) lists after this grouping by index, each private on open sites. In each grouped list fewer than k closed spans can be pairwise disjoint, since a choice of k could be installed successively and give at least \(k+1\) different prices. Thus at most k coordinates hit all spans, by the greedy earliest right endpoint rule.

Fix one such coordinate and one of at most k positive savings D. Among spans containing the coordinate take a maximal list with starts pairwise more than \(5r\) apart. The corresponding ends strictly increase when the starts increase, by the upper bound on price. Compare the earliest span with every later one. At most one later start can equal its end. For the others (2) gives distinct savings, since the earlier end and D are fixed. Thus there are at most \(k+2\) representatives. Each remaining start is within \(5r\) of one of them, and the corresponding end is within \(7r\) of its end. Two neighborhoods of radius \(8r\) cover all indicated bad sites for that representative. This gives (3). No upper bound on the number of links to an anchor was needed.

## 4. Long links have a bounded matching of tips and components

Select a maximal family of Z passages of price above r with disjoint tips and at most one passage from each Z. Its cardinality is at most
\[
                                  L=10^{30}K^{20}.              \tag{4}
\]
Indeed divide the P coordinates into at most \(4u/r\) bins of length at most \(r/2\). Each selected passage joins distinct bins. Among N members at one bin pair, the elementary increasing or decreasing subsequence theorem supplies a list of at least \(\sqrt N\) with both tips strictly ordered, choosing the direction on the second bin as needed. Traverse these links successively, using alternating intervening portions in their two bins. This is a simple skeleton path since the open Z portions are private, the two bins are disjoint and the orders are strict. The estimate of §2 gives \(\sqrt N\,r\le5m\le10u\). Summing over bin pairs and using \(u/r\le2\cdot10^6 K^5\) proves (4).

Keep H the set of at most \(2L\) selected tips. Exclude from consideration all contacts of selected Z, and all contacts of the at most two Z containing an end of f when it was omitted. This costs at most \((L+2)(k+1)\) sites. Also exclude the two possible f ends on P. For every other Z, every passage above r has a tip in H, or it could be added.

## 5. At a remaining good anchor

Consider an internal anchor i outside (3) and these exclusions, with a Z passage incident to it. There are at least three anchors on P since \(u>2B\). The component Z has at least three contacts by 3-connectivity of R. Neither omitted link can help it attach anywhere else. Call a contact near if its coordinate is at distance at most r from i, counting i itself.

There are at most two near contacts. Indeed any passage between them has price at most the span, hence at most \(2r\). If strictly cheaper it makes i bad. Equality for all pairs of three pendant leaves contradicts §2. Every far contact j belongs to H, since a passage from i to j with price at most r would have positive saving, and a longer one requires a selected tip.

### Two or more far contacts

Assign such an i a pair of distinct far tips \(a<b\) in H. For this one pair and one of the three regions \(i<a,\ a<i<b,\ b<i\), take one such i per Z. There are at most \(k^3+1\) chosen coordinates. For \(i<j<a<b\) use links \(ia,jb\) from the two different components. Formula (2) puts \(2(a-j)\) in \(\mathcal D+\mathcal D-\mathcal D\). Fix the earliest i to bound the other j. Reflect for the last region. In the middle, \(a<i<j<b\), use \(aj,ib\) and obtain \(2(j-i)\) in the same set. Thus even counting all the at most \(k+1\) positions per Z, all these sites cost at most
\[
                          3(2L)^2(k+1)(k^3+1).                \tag{5}
\]

### Only one far contact h

There are exactly two near contacts i and j. The physical graph T of Z with just its two incidences to the two near **labels** retained (all corresponding links and all internal expansions, no link to h) is 2-connected after adding ij. Indeed in the skeleton deleting an internal site must leave every piece joined to i or j, by 3-connectivity on deleting that site and h. Deleting i or j leaves connected Z attached to the other. Substitution of two-port networks for the remaining edges preserves 2-connectivity after completion. Every i,j path has exactly the same price \(d_0=|i-j|\), as its tips are near.

Fix such a path Q. Count the internal positions on Q that can reach h in the full Z test, off Q after departure and avoiding both near labels. By the two continuations of [ComponentPrices §1](ComponentPrices.md#1-the-endpoint-identity), there are at most \(k^2\). Each of the two price lists used there has size at most k since both are Z passages between P anchors. The assertion uses no lifting through an intermediate anchor.

In T retain Q and all components off Q not touching an omitted h link, with all their incidences to Q. Here touching means containing a skeleton end of such a link. The retained graph completed by ij is 2-connected, since each retained off-path piece with its attachments stays connected to Q after any one deletion, as in T. The only new possible degree losses off the poles are at Q sites just counted. A dropped component entered from Q leads inside Z to an omitted link and thence to h without another Q visit. Every retained interior bivalent other than these exceptions was bivalent in the original F. In particular the clean distance tests apply. Use clean strands at the constant price to get
\[
                                 d_0\le3000(k^2+1).
\]
Every cycle of T completed by ij has length at most \(2d_0\), by the two disjoint approaches of §2 and the separate case using the closing edge. Hence any simple path there has length at most \(4d_0^2\). An elementary verification is given below. A passage from i to h in Z uses a part of such a path followed by **one** physical link of price at most B. It therefore costs at most \(4d_0^2+B<r\), contrary to the far contact requirement. This rules out the last case.

For the path estimate, on any simple path in a 2-connected graph of circumference c take the minimal chain of strictly covering links of [FreePair §§4–5](FreePair.md#4-low-loads-and-a-long-bypass). The open supports are private and every link spans at most c edges by its own cycle. All the links lie on one cycle. In the notation there use the first portion from the first left end to the second left end, all portions from \(b_{i-1}\) to \(a_{i+1}\) at interior links, and the final portion between the last two right ends. These connect the odd-indexed and even-indexed links into two advancing chains joined at their two ends. Zero-length portions are allowed. For just one covering link use its own cycle. Thus there are at most c links and their spans cover the path. A one-edge path is immediate. This proves the \(c^2\) estimate.

## 6. The remaining sites

Along P at most \(k-1\) child traversals have two different prices, by independent substitution on the same skeleton path. Charge their internal sites at cost at most \(kB\). Any other traversed link is a path of at most three edges by clean strands, and its interior sites are true bivalents in F. Exclude also the two endpoints of P. Apart from all positions paid in §§3–5, a remaining internal anchor has an additional chord by minimum degree in R. If the chord has even one cheaper choice it is charged by (3) since \(B<r\). Thus its expansion is a path at the exact P separation. It cannot be a single edge, by simplicity of R and nonconsecutiveness of its ends on the skeleton path. Length two would give a square. The remaining possibility is a path of length three with two clean bivalent internal sites.

In a run of three consecutive unpaid **physical** positions, each must therefore be either an internal bivalent of P or the end of such an exact three-step chord. A bivalent and a chord end cannot be adjacent, since that bivalent and the nearer chord bivalent would have a two-step path. Three bivalents are excluded for the same distance. Two chord ends at distance two cannot be the ends of the same chord. Take the farther bivalent on each of their chords. Their two chord approaches and the two steps of P between the ends form a simple six-edge path between distinct clean bivalents. This is forbidden. Hence every triple has a payment.

Combining (3)–(5), the terminal exceptions and \(kB\), gives
\[
 u+1\le 3\{50rK^5+(L+2)(k+1)+4+
                    3(2L)^2(k+1)(k^3+1)+kB\}+2 .
\]
The r term absorbs, and the remaining terms fit (1). This proves the rigid estimate.
