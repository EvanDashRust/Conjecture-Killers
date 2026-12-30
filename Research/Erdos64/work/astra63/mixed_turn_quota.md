# Arbitrary mixtures of bare sites and bounded three-port pieces

30 December 2026 UTC. A finite logical packing theorem. This extends [the variable-turn quota](short_quotient_packing.md) to allow arbitrary bare sites in the same graph. In the physical version there is no parity hypothesis beyond having the indicated actual passages. There can be many triangles or other bounded pieces of small physical girth. The length threshold below concerns the **quotient**.

## 1. Physical result

Take a simple subcubic quotient Q of order n replacing each site by a separate connected physical piece of order at most B, with \(B\ge2\). Each quotient edge has a real unit seam between the corresponding pieces. Retain only the chosen seams. For each pair of distinct incident seams require either a common contact vertex in the piece, or two simple passages between their contact sites whose lengths differ by one or two. This allows arbitrary mixtures of singleton sites and larger pieces, including repeated sockets.

Every simple logical circuit has a physical realization at any independent choice of its passages. One piece is used just once there. The internal alternatives can overlap. A common-contact turn contributes augmented length one. A passage in a larger piece is charged its true length plus one for an outgoing seam.

Put
\[
           G=10^{50} B^8,\qquad z=\sum_{v\in V(Q)}(3-d_Q(v)).
\]
If the physical graph has no dyadic simple cycle, and \(n>0\), then

1. at logical girth at least G one has \(n<10z\),
2. each maximal packing of vertex-disjoint logical circuits of orders at most G covers s sites satisfying \(n\le 10z+11s\).

Indeed the second conclusion follows from the first by removing the packing as in [the earlier proof](short_quotient_packing.md#1-statement). In particular the threshold applies to any cubic assembly of **triangles and ordinary vertices with arbitrary adjacencies** and simple quotient, whether or not the actual graph has large girth. A cubic quotient needs at least one eleventh of its sites in the stated packing.

## 2. Baselines, tree labels and scales

Choose a baseline passage on every turn from a fixed spanning tree of that piece. This choice is independent of the two specified flexible options. At a trivalent site let \(d_{ij}\) be the three internal tree distances. They sum to an even number, since the three tree paths together use every participating tree edge twice. Assign to incidence i the integer
\[
                              a_i=(d_{ij}+d_{ik}-d_{jk})/2 .
\]
The sum at each pair is its tree distance. At a bivalent site simply divide its one distance into two nonnegative integer summands. Give a quotient edge length one plus its two assigned incidence integers. The sum on every logical simple circuit is exactly its **undoubled** physical baseline. This includes turns of singleton sites. The rest of the proof works for abstract menus too if they have an integral baseline of this form and the required positive price bounds, with every rigid turn having price one and its two incidence summands both zero.

Assume \(z\le n/10\) and logical girth at least G. Use [the greedy shortest polygons and fractional tree links](short_quotient_packing.md#2-greedy-polygons-and-small-tree-labels), with B in the role of \(B_*\). Thus the logical polygons have total order \(S\ge0.45n\), the tree labels have order at most \(r=\lfloor G/(10^6 B)\rfloor\), and the link weight E is at least \((S-z-4n/r)/2\). In particular \(E>0.38S\). At the dyadic scale \(t=2^j\ge G/2\), active polygons have orders from t to \(2t-1\), and larger polygons are passive windows of order at most \(t/(128B)\). As there, each contact has weight at most one, each label occurs at most twice per site, and the link count per site pair is at most 400.

Put
\[
   \lambda=10^{-6}/B^2,\quad L=10^{16}B^4(j+1),\quad
                   N=1000L,\quad H=1000N .
\]
Call a position on a selected polygon marked when its two polygon seams have distinct contacts in the piece. Whether a given site would be marked can thus depend on the turn. A polygon of order m at its own scale t is dense if at least \(\lambda m\) of its sites are marked. Otherwise call it sparse. Remove all links whose contact on a sparse polygon is marked. This costs at most \(\lambda S\) in total, charging each sparse polygon once, since its total weight per physical quotient contact is at most one. In what remains only unmarked contacts at a sparse polygon are used for departures or arrivals.

Use consecutive logical blocks on an active polygon, with sizes D between \(\lambda t/32\) and \(\lambda t/8\) on dense polygons and between \(t/(256 B)\) and \(t/(64 B)\) on sparse polygons. For instance use nominal block sizes \(\lfloor\lambda t/16\rfloor\) and \(\lfloor t/(128B)\rfloor\) respectively, adding the remainder to the last block. These are **logical** counts before weighting.

## 3. Sparse turns and their choices

For a sparse polygon let the baseline augmented prices along its circular turns be \(p_x\in[1,B]\), and put \(A=\sum p_x\). Since only a fraction below \(\lambda\) is marked, \(A\le(1+B\lambda)2t\). Within a block give each position the coordinate obtained by summing the \(p_x\)'s of the preceding positions in the block. The coordinates lie in an interval of
\[
                 D'=\sum_{x\text{ in the block}}p_x
                          \le D+2tB\lambda\le1.001D
\]
consecutive integers.

When distinct available positions x,y in this block are used, each has its two polygon contacts coincident. For each endpoint i write \(e_i\) for the tree distance from the third seam to that common vertex. If d is the absolute coordinate difference, the baseline passage along the block, including both contacts, costs \(d+1+e_x+e_y\). The complementary passage costs \(A-d+1+e_x+e_y\). This follows because each endpoint has the same tree cost in either direction. Thus the optional change is
\[
                           g=A-2d,\qquad 0.9t\le g\le3t .           \tag{1}
\]
Use [the online half-gain rule](unbounded_polygon_scales.md#3-paths-at-one-scale) on just the sparse turns in order. Pair successive odd g's, using one h equal to half their sum, and use an individual h equal to half of each even g. Each list for a completed h is of the form \(C-d\), with one C fixed for the step. Use successive batches of \(2L\) completed entries. There is no online residue choice required on a dense turn.

We record the changed bounds for [the Fourier proof](unbounded_polygon_scales.md#1-sparse-choices-on-a-short-block). When at least \(0.36D\) positions are eligible this gives at least \(0.359D'\) different positions in the new coordinates. Work up to modulus \(6t\) with character tolerance \(\epsilon=10^{-6}/B\). For characters of order greater than two the same triple spacing or parity-split estimates give at most
\[
                       \max(D'/3+2,\ 6\epsilon D'+96\epsilon t+8)
                                 <0.34D'
\]
near-zero positions. In the second estimate use \(\|2\alpha\|\ge1/(6t)\). Thus the expected character gap is at least \(10^{-13}/B^2\), using \(1-\cos(2\pi u)\ge8\|u\|^2\). The same reciprocal potential contracts at rate at least \(10^{-14}/B^2\) per step while the target is unchanged. Our L gives \(6t\exp(-100 B^2(j+1))<(6t)^{-2}\). Each complete batch has even subset sums divided by two projecting onto every residue modulo each integer through \(3t\). These sets have maximum at most \(M=3tL\) in the divided units. Each increment in these divided units contributes four times its value to the actual price.

## 4. A long return

Grow through distinct active polygons and passive windows with distinct link labels as in [the blocked-neighbor proof](short_quotient_packing.md#3-a-scale-and-its-blocked-neighbors). On active internal turns stay inside the specified block and begin on the short arc. A circuit made of one or two disjoint consecutive sections with at least N internal active turns in one of them, and at most twenty further site visits, has baseline v satisfying
\[
                                 v\le ut/8+100Bt,                  \tag{2}
\]
where u is the total number of internal active turns. Indeed short active arcs cost at most \(t/32\) by the block bounds, passive windows at most \(t/128\), and label interiors at most \(Br\). This is the same count as for variable turns in [the earlier proof](short_quotient_packing.md#4-long-section-prices).

We prove that \(4\mid v\) forces a dyadic choice. Put \(K=10^8 B^3\).

**At most \(K+3\) internal dense turns.** Leave those turns fixed. The long section has at least \(N-K-3\) sparse turns. As in the original online proof, at most four odd turns have partners missing from their section, and at least two whole batches are available within the long section, away from both boundaries. Take the two batch sets in divided units from §3. Pair the remaining odd h entries and divide their sums by two, dropping at most one entry. Divide the remaining even h's individually by two. These further moves are at most \(3t\) in divided units. The combined maximum W satisfies
\[
              4W\ge0.9t(u-K-3)-18t-24tL .
\]
Indeed each lost odd turn costs at most \(3t\), one h at most \(6t\) in physical units, and each initial batch at most \(12tL\), even completely ignored for this lower bound. Thus \(W\ge5M\) and \(4W\ge v+24M\). The [two-set filling rule](unbounded_polygon_scales.md#2-a-consequence-for-prices-divisible-by-four) gives every multiple of four between \(v+8M\) and \(v+4W-8M\), so gives a dyadic.

**More than \(K+3\) internal dense turns.** A long arc on such a polygon retains at least \(\lambda t/2\) marked vertices strictly in its interior, since the short block covers at most \(\lambda t/8\) positions. On this long arc use the smaller of the two flexible offers at every turn between distinct contacts, and price one at every turn with a common contact. At an endpoint this refers to the new turn with the external seam, even when the old circular turn was unmarked. Changing a dense short arc to this new long arc gives a positive gain between \(0.9t\) and \(2Bt\).

From \(K+3\) such changes choose at least K whose combined gain is divisible by four. Indeed among any four integers there is a nonempty consecutive sublist with sum zero modulo four by the five prefix sums. Repeatedly extract such groups until at most three remain. Perform the chosen changes and reserve those long arcs, at new price \(v'\) satisfying
\[
                 4\mid v',\qquad v'\le v+2Bt(K+3).
\]
The reserved interiors supply at least \(K\lambda t/2\) optional gains of one or two. Group fours of ones and pairs of twos to obtain every multiple of four from zero to at least \(K\lambda t/2-5\ge8Bt\).

On all other internal active polygons allow a change to the long arc, using (1) on a sparse one or the dense rule above. Group these gains into sets of at most four with sum divisible by four, again dropping at most three. Every group gain is at most \(8Bt\). The reserve absorbs them without gaps on the multiples of four. Their combined sum is at least \(0.9t(u-K-6)\ge v'\), by (2), \(u\ge N=10^{19}B^4(j+1)\), and \(K=10^8B^3\). The resulting interval through \(2v'\) contains a dyadic. The two types of moves use different polygons, and all adjustments within a reserved long arc use different logical sites.

## 5. Counting

Use the extension and deletion proof in [the short-cycle quota](short_quotient_packing.md#3-a-scale-and-its-blocked-neighbors). There is one change of parity convention. Take the actual integer baseline labels of §2 when measuring positions and approaches in the nested returns. One of the three returns has **physical baseline** divisible by four. The changes proved in §4 therefore apply. At passive sites the shorter-window condition is unchanged. At active sites the exclusion budget preserves \(0.36D\) different positions, since
\[
                       400(4H+20)\le0.015D
\]
even for the smallest dense blocks. Indeed \(H=10^{22}B^4(j+1)\), \(D\ge t/(32\cdot10^6 B^2)\), and \((j+1)/t\le (168+8\log_2 B)\cdot2/G\). Consequently each link can be paid for either at \(3D/8\) per active block or at \(400(4H+20)\) per passive window.

For the constants use \(j_0=\lceil\log_2(G/2)\rceil\). The total passive charge is bounded by
\[
       260 BS \sum_{j\ge j_0}400(4H+20)2^{-j}<0.001 S,
\]
using \(\sum_{j\ge j_0}(j+1)2^{-j}=(j_0+2)2^{1-j_0}\). The active charge is at most \(3S/8\) in total. Even together with the discarded \(\lambda S\) this contradicts \(E>0.38S\).

This theorem is a written finite argument. In particular the bare positions need not be enumerated, shown to be independent or bounded in number per corridor. The density classification is made separately at each selected polygon.


## 6. Full pieces with three or four seams

Here is a way to apply this to actual low-girth graphs. Let H be finite, simple, 2-connected and dyadic-free, with minimum degree at least three. Partition it into nonempty connected pieces, each of order at most B. Take every edge between distinct pieces as a seam, allowing parallel seams in the quotient.

* If every piece has exactly three seams, every maximal packing of logical circuits of orders from two through G covers at least one eleventh of the quotient sites. Parallel pairs count as logical circuits of order two.
* More generally suppose each piece has at most four seams. For any subcubic selection of seams, keep that selection, including all quotient sites. Require the following at each selected turn between distinct contacts in a four-seam piece. The route in the block tree of that piece passes through at least one nonbridge block between the contacts. Then the packed-site bound \(n\le10z+11s\) holds, with deficit in the selection. In particular every selection works when all four-seam pieces are 2-connected.

For either claim first remove the packed sites. The remaining quotient is simple and of girth above G by maximality. This costs at most one additional deficit per removed site. The turn requirement of §1 is inherited from the original pieces before any removal, by the following argument.

Fix a pair of seams of a piece at distinct contacts x,y. A nonbridge block along the route between them has distinct entry and exit sites, possibly x,y themselves. Every bivalent in that block other than its two poles costs a **different** seam other than the original pair. Indeed by the full degrees the site has an external seam there or a branch off the block. Each such branch must lead to a seam by 2-connectivity of H, since otherwise deleting its attachment separates it. The branch cannot contain x or y by the choice of the block route. The number of extra bivalents is thus at most two. Apply the [fixed-pair two-spare theorem](fixed_two_spare_step.md) in this square-free 2-connected block and extend the two passages by the same routes on either side. The full piece supplies the two required prices.

It remains to justify existence of such a block if the piece has at most three seams. If the route consists entirely of bridges it is a path with at least two sites. When charging x and y one selected seam each, every site of this path has still used just two incidences. Each needs another seam, directly or through a branch off the path. As above the branches attach at individual path sites and must reach different seams. This takes at least two additional seams, impossible. At four seams the exceptional all-bridge route can only consist of one edge.

This application makes no hypothesis on how the girths of individual pieces compare to their orders. The logical circuits counted in a packing need not themselves lift to dyadic cycles. A nontrivial remaining case is when many bounded logical rings persist after the three-port contraction.

The [control script](check_mixed_turn_quota.py) and [receipt](check_mixed_turn_quota.txt) exercise the common-contact corrections, dense adjustment, and thresholds.
