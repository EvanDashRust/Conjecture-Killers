# Finite exact cells with large arms

These are conditional deterministic inputs for a trunk all of whose 2-connected blocks are finite and exact at the two continuing sites. They give a replacement for the D,W-only word calculation. The finite comparison and marking assumptions are stated separately. In particular a rigid direct contact in the proof is allowed to give an opening with a large W.

## Exact pairs inside a finite block

Let a finite bare 2-connected block B be exact of common length l at p,q. Use the [parallel decomposition](exact_line.md#parallel-parts-and-the-unused-branch) at these poles. We do not assume the decomposition is binary. Every internal vertex x of a **proper** parallel constituent has two distinct path lengths to **every** other vertex of B.

Indeed let A be its outer alternative. For a destination y outside its open interior, x can reach the initial pole p with two different lengths. Travel through its containing parallel constituent directly or from the opposite end after traversing a different alternative. The two costs differ by twice the positive remaining distance from x to the far pole of that constituent. For \(y\ne q\) continue from p towards y through the other outer branch, if necessary. Choose the continuation in the other outer alternative to avoid q. It misses both x,p paths except at p, even when one x,p path visits q. For y=q use the reversed argument.

For any two sites internal to A and on a common passage through A, the segment between them has length \(d<l\), whereas the rest of that passage and another whole outer alternative give \(2l-d\). If no common passage contains them both, descend to a parallel constituent H within A in which they are internal to different alternatives. This descent follows from the fact that series choices can be combined. Put h for the length of H, strictly less than l since A itself is a series of at least two parts. At positions i and j the routes through either pole of H cost \(i+j\) and \(2h-i-j\), so one costs at most h. There is also an exterior path of length \(2l-h\) between the poles of H, given by the complement of an H passage in the outer cycle. Joining the two sites to opposite poles on their own alternatives and using that path costs more than h. All comparisons are of simple paths in B.

## Input at a bivalent

The apex z in the notation below stands for an external label. Different actual labels need not agree. Work with the following four possible types at every interior bivalent.

* D supplies a finite arm of price 1.
* V supplies a finite arm of power price \(p\ge4\). This includes a bounded full ordinary two-lead slot.
* R supplies finite prices 2 and \(Q-1\) for some power \(Q\ge8\). For a bare lead and a pole with a terminal edge, the price-two option is immediate. Adding a two-edge passage to the pole forces the second option. The terminal edge cannot be in a triangle, by [the terminal comparison](two_edge_rows.md#actual-midpoint-choices), so the power cannot be four.
* W supplies a full ordinary pole with at most one lead. No bounded price at W is assumed.

Require that any pair of retained **finite** arms at distinct sites plus any simple connector in the trunk cannot give a power. This includes use on different cells, with private supports off the indicated endpoints and the apex. For bounded tests in a local law it suffices to require this on finite transfers. The following local conditions are used as well.

1. Two W's cannot be adjacent, nor can three neighbors of one vertex all be W. On a **bivalent chain** there is no W at distance two from another W.
2. The triples WVV and VVW are absent on a bivalent chain. At the two first positions of two alternatives read from the same pole, the prefix VW on one prohibits either W or VW on the other.
3. A pure pair of alternatives carrying W has some D or R on the pair.
4. Every proper parallel constituent is clean in the sense of [the clean exact theorem](exact_two_sites.md). Its internal bivalents are all armed by bounded D,V choices there, including the one-incidence extension for spare arms. Their costs and the spare-arm costs are finite in the law. Also require these interior decorations to admit the common fold with a W immediately outside either pole of that constituent. The additional requirement concerns the W and those internal contacts only. It is supplied by the same variable-at-the-interior test when this is available.

Here are some sufficient checks for 1 to 3. W,W and W,V pair exclusions give the adjacent and three-neighbor rules by [terminal trees](terminal_trees.md). They give WVV and VVW by the one-site comparison and the two adjacent VW prefixes by [the two-site comparison](exact_two_sites.md#the-short-comparison). The combination W at the first site and VW across the pole uses a one-site test centered at V, with W at distances one and two. They give condition 3 since, in the absence of D or R, a pure pair would fold successfully and the clean theorem excludes W. For a W,V,W triple use one site with the two W's and the V. For W,R,W use the same test with the extra nonbare contact of R one step away, provided the W,V pair tests apply to this exposed exit. This last V now pays one extra unit. **W,D,W needs another test.** If the D endpoint is a later hub y still accessible in the reference G, two disjoint occurrences using it force a W,W opening: take the two D bases as the branch sites of the comparison, use their two W neighbors each, and connect the bases by their two edges through y. The comparison has no deficit. It applies also via an actual packing site if the bounded-on-path fold rule there is used. This charges such positions to the number of later hubs. For earlier sparse labels one can instead exclude repeated positions of this kind by the controlled-label tests on bounded paths. The numerical arguments below use 1 to 4 as hypotheses. They do not supply those tests when there are additional unresolved incidences.

## Signed images

For a cell of length l from left to right, let a be an actual left-to-label price via an interior mark and b an actual right-to-label price. Enter the left image a if some b has
\[
                              a+b-l
\]
a power of two at least two. Enter the right image b if some a works. The choices on the **same** cell need not be simultaneous. One may also use endpoint powers via an unused alternative when the opposite terminal avoids that arm, by the same formula. Count the two image sets separately. In a serial string of cells with coordinates starting at x on one cell, project its images to \(x+a\) and \(x+l-b\), respectively. Different cells have no collision within a sign by [the signed-price argument](constant_w2.md#signed-price-certificate). A bare gap with finite contacts supplies both projections at each of its marked internal sites.

In the count below a power p at position i of a pure alternative gives left accesses \(i+p,2l-i+p\) and right accesses \(l-i+p,l+i+p\), by going directly or around the other alternative. The first of each is automatically counted. Some of the longer ones are counted too. In particular, if \(i+p\) is a power then \(l+i+p\) is a right image. These are **true alternative paths**, never a reflection across an inaccessible gap. The finite-label pairing test is needed only with other cells, not between two incompatible options of a single cell.

The score of a cell is the total image count minus l. A consecutive bare gap of g links with W-separated-by-at-least-three indices has score at least \(g-2-2\lceil(g-1)/3\rceil\) for \(g>0\). A zero gap costs zero. Every gap thus loses at most two. A loss of two requires \(g=2\) and a W in the middle. A gap beginning or ending next to two W neighbors of its endpoint cannot have this loss.

## A proper parallel constituent

Each clean proper parallel constituent of length h has at least \(h+5\) images, including powers at **both** poles. Indeed choose a through route. Assign a finite power at every internal bivalent and at every split or merge via its unused alternative, including the outer two poles. Spokes at distinct positions are compatible apart from a matching of opposite assignments via the same unused alternative. The position i with power p gives both \(i+p\) and \(h-i+p\). A collision between compatible positions would force a power on the segment. A matched pair loses at most one image since the two same-sign coincidences require opposite strict inequalities. Both its costs are powers at least two, hence no loss is possible at an odd separation. In particular at h=3 no loss is possible. For \(h\ge5\) the total is at least \(2(h+1)-\lfloor(h+1)/2\rfloor\). This is at least \(h+5\) for \(h\ge5\) except at 5, and at 5 every parallel length is 3 or 5, since lengths 1,2,4 are impossible. So at 5 too all assignments avoid collisions.

A complete block with an outer alternative containing k positive proper parallel constituents in its flattened series therefore has score at least \(5k-2(k+1)\). This is at least four for \(k\ge2\). For \(k=1\) neither adjoining bare stretch may have the full loss two. Such a stretch would have a W as its only internal site, adjacent to a pole of the proper part. Keep that part and its internal decorations and suppress the W onto its near pole. Condition 4 ensures this still folds successfully. The one-defect contradiction excludes it. Thus the score is at least three in this case as well.

## A pure outer block

It suffices to keep any two alternatives. If both have no W, every internal site has a power. When \(l\ge5\) either alternative alone gives \(2(l-1)\ge l+3\) images. At \(l=3\) require the ordinary private decorations of D,V,R for this case, with a successful joint fold, so the preceding clean spare-arm argument applies. This is automatic if V or R is a full ordinary pole with up to two leads and the fold is valid. Alternatively it suffices at \(l=3\) that the unused alternative supply a finite power at one endpoint, using the triangle comparison on a V or the nearer D or R.

If a W occurs in the chosen pair, let \(m\) be the greater number of non-W positions on an alternative. The score is at least \(2m-l\), by same-sign distinctness on that alternative. Thus \(l\ge15\) and \(l=13\) give score at least three, since
\[
 m\ge l-1-\lceil(l-1)/3\rceil.
\]
Lengths one, two, four and eight are forbidden. The remaining calculation uses no assumption about the availability of an antipode as an external arrival.

The [checker](check_finite_cells.py) generates all pairs satisfying the local word rules, places the prices 1,2 at D,R and tries every power at least four at V, subject to the simple power exclusions along **both** cycle arcs. It computes the two image sets using every direct and complementary distance to an internal arm, keeping all sums \(a+b-l\) that are powers at least two. It initially ignores all secondary prices.

The power search is finite. Take the first power \(P\ge8l\) and replace every larger power by P. This preserves every required physical exclusion. Indeed a sum with one large term could hit a power only if its additive remainder is zero, since the other term below P is at most \(P/2\) and a bare correction has absolute value at most \(3l\). A positive physical distance rules that out. With two large terms the compressed physical sum is strictly between \(2P\) and \(4P\). Nor can this increase the number of signed images. The new images from one large term with zero remainder were already qualified at the original price. For two compressed large terms, the only new possible test is zero net correction, so the two access distances add to l. This requires two direct accesses at the same position, whose images already qualified separately by the identical-arm choice. When mapping earlier images to the compressed ones, no single earlier image can split. A physical coordinate distance is at most \(2l\), and two prices of which at least one is above P either agree or differ by at least P. This proves the lower-count use of compression.

The [receipt](check_finite_cells.txt) leaves only the following ordered word pairs and their reversals or interchanges at score below three. Scores are lower bounds from the primary choices.

| l | Remaining possibility | Lower score |
|---|---|---|
| 3 | VR with VW, or VW with RW | 2 |
| 5 | RVWR on both alternatives | 1 |
| 6 | See receipt. Two W neighbors at one common pole | 2 |
| 7 | WVRRVW on both alternatives | 1 |
| 12 | See receipt. Two W neighbors at one common pole | 2 |

For 3 take an R next to a pole. Its \(Q-1\) option mentioned above gives a power Q from that pole, hence a reflected image \(3+Q\) from the other pole. This is new. The earlier R images there were at most seven. At a V the access distance is among 1,2,4,5, so a collision would give two powers differing by one or two with one at least eight and the other at least four. For 5 use the R next to each pole, obtaining a new image \(5+Q\) on each side. The previous R images were at most eleven, while at V the bare distances are among \(2,3,7,8\). A difference of two or three is again impossible. Here and in the next test the comparisons are on the **original**, possibly uncompressed powers.

For 7 use the R at position 3, with price \(Q-1\), and the R at position 4 with price 2. Their direct left and right accesses sum to \(7+Q\). Thus \(2+Q\) is a left image. It is new. The old R images were among \(5,6,12,13\), and none equals \(2+Q\). The possible V access distances are \(2,5,9,12\). The only power difference among \(0,3,7,10\) possible with these sizes and signs is zero. In this case the V at position 2 has price Q. First note that if the two position-2 V prices differ, their primary direct left coordinates are distinct, and so are their primary direct right coordinates. They cannot meet the other V position by a difference of three, and they cannot meet either primary R coordinate, by the same-arm exclusions with the R sites present in each alternative. Thus the primary direct views alone already give five images on each side. The same applies to position 5. We may therefore take the V prices to be identical across alternatives at each fixed position. The collision with a V of price Q would now already be forbidden on its own alternative by using the neighboring R price \(Q-1\) and the intervening edge, a total of \(2Q\). This proves the gain of one left image. Reversing the calculation at position 4 gives a new right image as well.

Consequently **every nonbridge cell contributes at least three more images than its length, except that two are enough when one pole has two W neighbors inside the cell**.

## A two-ended stationary string

Consider a unimodular two-ended trunk with no finite sides, all blocks finite, ordinary powers in finite marks and the preceding contact rules almost surely in every fixed finite test. Each cut site splits the two ends, and the block tree is a double ray. Orient it by a uniform choice of an end. At a nonbridge use the two cut sites as poles, and assume they are an exact pair. Take cells to be the nonbridge blocks in this order. Between them lie runs of bare bridges. No uniform bound on the sizes of the cells or on their finite contact prices is needed here.

Write \(n_2,n_3\) for the numbers of score-two and higher-score cells in a finite consecutive string, \(n=n_2+n_3\). Count the n preceding bridge gaps as well, each attached to the next cell. A gap of loss two needs a W next to **both** adjacent poles, and so occupies two unprotected ends of cells except possibly at the outside of the string. There are at most \(n_2+2n_3+2\) such available ends. All other gaps lose at most one. Thus the total score of these cells and gaps is at least
\[
                     2n_2+3n_3-n-(n_2/2+n_3+1)
                       = n_2/2+n_3-1 .
\]
Use a deterministic finite collection of witnesses per cell with the proved count, trimming any excess so at most \(l+5\) images remain. For a gap count its two direct images at each armed position. Choices are measurable from the data and may use independent tie-breaking labels.

If there are cells then they recur in both directions. A first or last would be a distinguished finite set, impossible by mass transport. Condition on the positive-probability cell event and then on being a left pole of a cell. The induced law under shifting to the next such pole is stationary by transport, since each has precisely one successor and one predecessor. A cell and its preceding gap have finite expected total length by allocating their actual route sites to the pole with a half-open convention. This allocation has disjoint sets of senders. The required conditioned root event has positive probability since every site is at finite distance from such a pole. This uses the unimodular trunk law, not a uniform law on a list weighted by unbounded attachment volumes.

For a fixed integer K keep images only from cells and gaps of length at most K and whose witnessing finite prices are at most K. In an interval of total length T all these signed images are distinct after shifting the negative signs forward by a fixed dyadic greater than \(8K\). Within a cell this follows by counting distinct images per sign and shifting beyond all local offsets. For a mixed collision across cells, the later positive image would have to use an actual access joining to the earlier right access to give this dyadic. The reversed order cannot collide by the cost cap. For bare gaps apply the same argument at positions separately. Thus the total retained count is at most \(T+O_K(1)\). Take expectations in n successive cells, divide by n, and let n increase. Then increase K. The lower bound on the expected untruncated score is at least one half, a contradiction. One can also truncate by the price of each witnessed arm and route offsets individually. No variable longitudinal turn is used.

If there are no cells, on any n consecutive internal positions at least \(2n/3-O(1)\) are armed by the spacing of W. The usual two-image test with finite price cutoffs and stationary translation on the bare double ray is already impossible.
