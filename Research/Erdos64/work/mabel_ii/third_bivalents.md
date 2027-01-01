# A sharp one-third bivalent bound for congruent passages

1 January 2027 UTC. This strengthens [congruent size](congruent_size.md). The new charge counts each joint of a serial list according to its actual degree, including joints formed by identification. No degree cap, order minimum or exclusion of cycles longer than eight by itself is needed.

## 1. Statement

Let X be a finite simple network with different terminals x,y, 2-connected on adding their edge, allowing a single edge. Suppose X has no simple cycle of length four or eight. Suppose all simple x,y paths have the same length modulo an integer \(H>2\). Write b for the number of degree-two vertices **off the terminals**, and put
\[
                      D(X)=3b-(|V(X)|-2).
\]
Then an edge has \(D=0\), a two-edge path has \(D=2\), and every other such network has \(D\ge4\). If X is itself 2-connected then
\[
                   \boxed{\qquad 3b\ge |V(X)|+4.\qquad}          \tag{1}
\]
Equivalently \(D\ge6\) for a block. The bound in (1) is attained at arbitrarily large orders. Endpoints of a block are counted in its order, never in b.

For the proof take as modulus h either 4 if \(4\mid H\), or an odd prime divisor of H otherwise. It suffices to handle \(h=3,\ h=4\) and odd \(h\ge5\). A passage means a simple path between the specified terminals. All prices here are actual edge counts. Use
\[
                D_B=3b-|V(X)|=D(X)-2
\]
for a nonbridge block with its two prescribed ends. We prove the additional rules below simultaneously with (1).

* If \(D_B\le5\), the block either offers price one, or \(h=3\) and it offers both two and five, or \(h=3\) and it offers both three and six.
* For a link X with \(D(X)\le5\), one of the following entries applies. Its required offers are actual prices and therefore fix its residue. The entry giving just one price need not preclude other choices.

| Charge | Required offers | Restriction |
|---:|---|---|
|0|1|a single edge|
|2|2|a two-edge path|
|4 or 5|3|any h|
|5|2|any h|
|4 or 5|4 and 7|only \(h=3\)|
|4 or 5|5 and 8|only \(h=3\)|

Other charges and extra offers are harmless. In particular there is no charge one or three.

## 2. The induction

Use the [reduced rooted decomposition and ordered bands](../astra63/clean_strands.md#decomposition-and-clean-pieces) and [the interior-link identity](../astra63/two_differences.md). Only the decomposition and path-difference identity are needed from those notes. We give the accounting for this use. Every link is usable in a terminal passage, so congruence is inherited by fixing the rest of that passage. A serial occurrence is a chain of blocks and bridges with the two terminals at its extremes. There is no other hanging part since adding the terminal edge gives a 2-connected graph. A nonbridge block with prescribed poles decomposes as parallel alternatives, or as a simple 3-connected skeleton opened at a marker with private links. This is the usual rooted series, parallel and rigid decomposition. Even an actual pole edge is taken as its own parallel alternative if accompanied by others. The skeleton links of each such split are proper subproblems. Markers are never used as actual edges in a cycle test.

For a pure path of length l we have \(D=2(l-1)\). Otherwise compute D along the block chain as follows.

* Sum \(D_B\) over all nonbridge blocks. Each block end is being counted as a site with contribution minus one.
* Add one at a joint of two consecutive nonbridge blocks, since that full site was counted twice. At a nonbridge end coinciding with an exterior terminal add one, since the terminal is not counted at all.
* Add two for each intermediate site of two consecutive bridges. There is no other charge. In particular a joint of a bridge and a nonbridge has degree at least three.

Hence two nonbridge blocks already cost at least eight. For exactly one block with total charge through five, no two consecutive bridges occur. There are two outer leads or just one. With two, add two to each required block price. With one, \(D_B=4\) and one adds one to each required price. These give exactly the permitted link entries. A bare nonbridge alone has \(D\ge6\) once (1) holds for it. This verifies the serial and exterior bookkeeping, including the absence of any restriction on degrees at the poles.

It remains to prove the strengthened block assertion using the link table for proper subproblems. At a parallel split the block charge equals the sum of the link charges **less two**. The alternatives have equal residues. There is at most one edge by simplicity. Beside an edge any other alternative has charge at least six. Indeed a link of charge at most five and residue one could only be the \(4,7\) entry for h three, apart from a second edge. Price seven gives an eight-cycle against the edge. Thus this case costs at least four and offers one. If a two-edge path occurs, no other alternative can offer two because that gives a square. Every other alternative costs at least four, and at cost through five only the \(5,8\) entry with h three can match its residue. This proves the required conclusion at low block charge. In the absence of both an edge and a two-edge path the total costs at least \(4+4-2=6\).

## 3. Rigid accounting

Let \(x,y\) be the ends of the missing marker. The interior sites of the capped skeleton are divided into consecutive bands by the proper three-edge cuts containing the marker. Each band has \(v\ge2\) sites, connected internally, with \(e\ge v-1\) internal links. Consecutive bands have two seam links between them, with different ends on each side. On contracting the preceding and following shores, the local two poles are adjacent via the marker in a simple 3-connected skeleton. At a contracted pole there are just two links off the marker. In particular each band vertex has degree at least three after adjoining the two local poles. The band proof applies to the simple skeleton irrespective of its maximum degree.

Each internal link has price w satisfying \(h\mid2w\), by the [four-path identity](../astra63/two_differences.md). Fix a representative at every link, choosing the short required one whenever useful. The internal price sum on any simple cycle inside a band is zero modulo h. Indeed take two disjoint approaches to it from x,y, use both arcs with the same approaches, and use \(2w=0\bmod h\) on all its edges. The approaches exist in the 2-connected opened skeleton by Menger. Consequently the internal sums are differences of potentials in the subgroup killed by two. This also follows by a spanning tree. In an odd modulus every internal price is zero. At modulus four the possible potentials can be taken to be zero and two.

At a true end pole the prices of its arms into a band, adjusted by adding the potential at their band ends, are equal modulo h. Indeed take an internal path between two band neighbors and approach it from the opposite local pole to first contact. Compare the two approaches from the true pole via the two arms. Append a fixed path through any contracted shore at the opposite end if necessary. In a band with two sites these are just the direct and crossed choices. At odd h the prices of the two links at any one seam are equal modulo h as well. To see this choose a terminal route going through each band in order, with one arbitrary seam link per seam, joining successive entries and exits by simple internal paths, allowing zero length. Any seam choice can be changed alone, with the same outer choices. The internal cost differences vanish.

Put
\[
          T=\sum_{\text{bands}}\left(\sum_{\text{internal}}D_i-v\right)
                       +\sum_{\text{arms and seams}}D_i .
\]
All skeleton sites off the two poles have actual degree at least three. The open interiors are private. Thus \(D_B=T-2\). We prove \(T\ge6\), and when it is at most seven recover one of the stated price pairs. In all the small-cycle exclusions below, choose **one** permitted passage on each indicated link. Their union is a single simple cycle because the tested skeleton circuit is simple.

## 4. Odd moduli

Each internal link costs at least four for h three, and at least six for larger odd h, by §1. At a true end the whole list of arms, and similarly a seam pair, has cost either zero or at least four. There are at least two arms at an end. A lone positive charge below four would be one two-edge path against a unit, impossible at equal residues.

For odd \(h\ge5\) a band contributes at least \(6(v-1)-v=5v-6\). Two bands suffice, as does a band of order above two. In the single two-site band the four end arms cannot all be bare, by square exclusion. This gives \(T\ge8\) in all these cases.

Let \(h=3\) and suppose \(T\le7\). A band contributes at least \(3v-4\), so there are at most three bands, all of size two or three. At a three-site band the internal links form a tree, since three internal links already cost twelve. A two-site band of contribution at most three has an actual price-three rung by the table.

If there is just one band of size three and no other band, both terminal arm lists must be bare by the total budget. Both leaves of its internal tree meet both poles by degree, giving a square. A three-site band together with a second band fits only at total seven, with the other band of size two, its rung offering three, and all terminal arms and both seams bare. The three-site band is an end band. Its two leaves meet the true pole and both seams are at these leaves by the local degree test. Enter or exit at such a leaf using no internal step. At the two-site end the outer arms are available at both sites and one can use zero or three on the rung. The whole terminal prices three and six are therefore available.

In the remaining cases every band has two sites. With three bands all arms and seams are bare and all rungs offer three. Two adjacent such rungs and the two seams give an octagon. With two bands the arms and seams must again be bare. If both rungs offer three we get the same octagon. Otherwise at least one offers three, since two contributions of four or more already exceed the budget. Taking one seam and either zero internal links or this rung gives three and six.

With a single two-site band, at least one end must have positive arm cost by square exclusion. Thus exactly one end costs at least four, the other is bare and the rung offers three. At the former end the two arms cost at most five together. They are either both two-edge paths or a bare edge and a nonbare arm of residue one offering four and seven. In the latter case four, one and the price-three rung make an eight-cycle. In the former case the direct and crossed traversals give three and six, and \(T\ge6\). This proves the odd case.

## 5. Modulus four

Each internal link is even and costs at least two. At cost below six it offers an actual price two by §1. Any nonbare end-arm list costs at least four, since all its prices have one parity and the only charge below four besides zero is a two-edge path. Also two end arms whose residues differ by two cost at least four together.

Every band contributes at least \(2(v-1)-v=v-2\ge0\). We first check that each end band with its true end arms costs at least four when there are several bands.

* A two-site band either has rung cost at least six or a price-two rung. The latter forces the two arms at the true end to differ by two modulo four.
* At a larger tree band every leaf must meet both local poles. The contracted pole meets just two sites. Thus the tree is a path and every site meets the true pole, by the degree requirement. Any internal charge at least five already gives \(v-2+3\ge4\); otherwise adjacent sites have potential difference two and the arm cost is at least four.
* With \(e\ge v\) the band alone costs at least v. The only case to check is a triangle with all three prices two. Its cycle sum six does not vanish modulo four.

Thus two ends give \(T\ge8\). It remains to check **one** band at \(T\le7\).

If it is a tree, its leaves meet both true poles. Therefore at least one pole has nonbare arms by square exclusion. The other pole must be all bare. At size two a price-two rung disagrees with the bare arm potentials, and otherwise the cost is already at least eight. At size at least three all internal links must have cost two, since a cost of five or more gives \(v-2+3+4\ge8\). The leaves have equal potential by the bare pole. Hence the other pole's arms to them have the same residue.

If that other pole uses odd prices, at most one arm is nonbare. At least one leaf arm there is bare, so all leaf arms have residue one. A second bare leaf arm gives a square. There must therefore be just two leaves and the tree is a path. If the other pole uses even prices, three leaves already cost at least six there and \(v-2\ge2\). So again it is a path with two leaves. In either case a neighbor of one leaf on that path needs a third incidence. Its potential differs from that of the leaves, so it cannot meet the bare pole. At the other pole it needs an arm differing by two in residue from the leaf arms. In the odd case at least two nonbare odd arms now occur, costing at least eight. In the even case both leaf arms must have residue two, since residue zero costs at least six apiece. The new arm of residue zero again exceeds the budget.

Finally let \(e\ge v\), so the band costs at least v. If \(e\ge v+1\) it costs at least \(v+2\). For \(v\le5\) every cycle has length at most five. With all internal links offering two an odd cycle contradicts the potential and a four-cycle gives an actual octagon. A link not offering two costs at least six. If such a link occurs and \(e\ge v\), the only remaining possibility at \(T\le7\) is \(v=e=3\), with all terminal arms bare. The triangle has at least two price-two links, since two links costing at least five would exceed the budget. Its sites all need an arm. The two terminal neighborhoods have size at least two each and meet in at least one site. With bare arms this forces every site to have the same potential, impossible.

For \(v\ge6\) the only remaining cases are \(e=v=6\) or \(e=v=7\), all links offering two and all arms bare. The unique cycle is a six-cycle by the same parity and octagon tests. A leaf outside that cycle would meet both poles and equate their neighborhood potentials, although both colors occur at cycle sites needing arms. Thus the interior is just the six-cycle. Its two alternating classes have to be the two different pole neighborhoods. Choose two disjoint cycle edges, each with its price two, and the four corresponding terminal arms. They give an actual eight-cycle. This completes the induction.

## 6. Sharp family

Use two copies of the following rooted tree of height \(2j\), \(j\ge1\). At even levels before the last give a vertex one child and at odd levels two. Join the corresponding vertices of the two trees at **every even level**, including the roots and leaves. The two roots are the poles. This has maximum degree three. Its only bivalent vertices other than the roots are the \(2\cdot2^j\) leaf copies. The order is \(2(3\cdot2^j-2)\), giving equality in (1).

For detail, the graph is a parallel composition of the direct rung and the network through the next two levels, repeated inside the two branches of every binary split. A terminal path turns at just one even-level rung, hence its menu is \(1,5,\ldots,4j+1\). All simple cycles use precisely two rungs. Indeed the matching tree edges above every proper descendant subtree make a two-edge cut, so the visited original tree edges make a single simple tree path, using both copies of each edge, with rungs just at its ends. All other incidences at an interior tree site have been used up in the two copies. Thus cycle lengths are \(2+2d\) at even positive tree distances d, congruent to two modulo four. The graph is dyadic-free. It is 2-connected by the parallel decomposition, or since after deleting a vertex each remaining component of that copy still reaches a rung to the intact copy via the root or some leaf. This is a finite sharpness example for the local theorem. Its direct rungs illustrate why the proof of [cheap activation without units](sparse_midpoints.md#3-short-height-when-there-is-no-direct-option) treats that case separately.

[Controls](check_third_bivalents.py) and [receipt](check_third_bivalents.txt) include the graph atlas, charges of short link lists, actual exceptional links of residues zero and two modulo three, and the equality graphs. The weighted \(K_4\) tests use the mandatory prices with additional high residues permitted. These finite enumerations do not replace the band argument.
