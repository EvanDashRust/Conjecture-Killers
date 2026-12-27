# A finite limit on preserving all turns through repeated physical pieces

The [two-tree comparison](terminal_trees.md) uses two folded arms on a crossing cycle. Here a comparison may use uncoalesced three-contact pieces. The two exits can remain separate. The comparison can cut up interiors, expose new boundary sites, change incidences at high sites and use any number of pieces on a cycle. The tests below apply to **actual physical cycles**. The result limits a proposed preservation rule. It gives no counterexample to the unrestricted conjecture.

## The comparison

Let H be a finite nonempty simple comparison graph. Use either of the [two order minima](terminal_comparison.md).

* H has minimum degree at least three except for at most one bivalent, with order at most the one-defect minimum N.
* H has minimum degree at least three, with order at most the unrestricted minimum \(m_0\).

At equality require that H itself must contain a dyadic, for example by a justified earlier edge or representative choice. All prices count physical edges. The second case will use two copies of an end block when necessary. It does not assume \(N=m_0\).

Partition the edges of H into W, the edges within the pieces used in the move, and R, the ordinary connecting edges. Assume R by itself is dyadic-free. For an oriented simple cycle C let \(g(C)=|E(C)\cap R|\). Its **W data** consist of its cyclically ordered oriented W edges with an indication, after each, whether the next edge belongs to R. Require the following.

1. On every cycle meeting W the W data determine g. In particular, varying one nonempty R segment over alternative paths between the same ends with the rest of the cycle fixed cannot change g.
2. Give each designated entry i a set \(F_i\) of physical edges. A cycle activates i if it uses an odd number of edges of \(F_i\). Let \(h(C)\) count its activated entries. Every dyadic cycle activates at least one entry.
3. There are nonnegative costs \(d_e\) on the edges of H and \(G>0\) such that on all cycles
   \[
                  g(C)\ge Gh(C)/2-\sum_{e\in C}d_e .             \tag{1}
   \]

The entry sets need not be disjoint. At an entry site of a piece one can take just the piece edges there. Activation then means crossing from the piece to another edge at this site. There is no common-exponent condition.

**Boundary budget.** In an end block K chosen below let r count the entries that some cycle of K activates, and let M count sites incident in K to both R and W edges. Then
\[
               r\ge1,\qquad Gr\le24(M+1)+2\sum_{e\in E(K)}d_e .  \tag{2}
\]
This applies to arbitrary physical fragments in W, including any newly exposed sites. The bound itself holds locally in **any** 2-connected K of minimum degree at least three except for at most one bivalent, provided K meets W, \(r\ge1\), R has no square, and conditions 1 and 3 hold there. No exclusion of dyadics using W and no graph-order comparison are needed for this local inequality. The minima and condition 2 supply an appropriate K in the general statement.

**Pieces with an actual bivalent entry.** Suppose W is the edge-disjoint union of 2-connected pieces, each with at most p specified contact sites. They may meet only at contacts and every edge from elsewhere can meet a piece only at its contacts. Designate in each piece one contact which is bivalent inside that piece. Use its two edges as the activation test, one test per piece. Assume the cost sum on each block is at most D times its number of pieces. Then
\[
                                G\le48p+4D .                     \tag{3}
\]
This permits multiple simultaneous passages through a piece with many contacts. For three-contact pieces with no corrections the bound is 144. For a loss of at most L per passage through a piece, with at most b piece edges at any contact, one can pay \(L/2\) per incidence of a piece edge at a contact. A passage uses two such incidences even if it has length one. This takes \(D=pbL/2\).

## Application to repeated labels

Use the [terminal blocks and disjoint approaches](folded_density.md) on the prescribed disjoint packing paths. Take the physical expansion of each closed logical block **without its two exit slots**, with contact sites the entry and the two inward logical exit sites. This is 2-connected with the entry bivalent inside, as checked in [binary transits](binary_transits.md#passing-to-a-child). The two exit slots are private. The pieces in the trial H can also be replacements with the indicated contact and degree properties.

Consider a comparison requiring a literal lift of every crossing cycle via prescribed turns, one fixed physical approach per used entry, the exit slots at their actual labels and otherwise only the disjoint packing paths. More precisely require the W data to specify all the used original contact incidences and all the lengths off the packing, including the chosen exit-slot prices. For each crossing cycle C let a be the total of the old approaches and used exit-slot prices, and let j count the used packing edges. Require \(g(C)=a+j+c\) where c is determined by the W data and \(c\ge-\sum_{e\in C}d_e\). This covers keeping the old donor passages unchanged with \(c=0\), or paying for differences of old and new internal prices. For example a bounded per-turn loss can be charged to used edges when the block budget is verified. For this application take entry tests within W. On any one lift, require an odd arrival at one source per activated entry, at different sources for the different activations, and no other arrivals on the packing except at the used labels. The cycles using no entries must be harmless as well.

The packing edges in such a lift are determined by these data. The arriving incidences prescribe their parity boundary, including repetitions of a label. Two different edge subsets with this boundary would differ by a nonempty even edge set in a forest. Thus condition 1 holds even if the turns are reordered or a further label is traversed on a packing segment.

Impose spacing at least G along each packing path between all selected sources, and also between each source and every used label. Each activated entry gives an end of a nontrivial used packing segment. The other end is another source or a label. The segment costs at least G and pays for at most two entries. This proves (1). The prices of approaches and exit slots need no upper bound.

At fixed G and desired multiplicity d this spacing is affordable **before** choosing a density family. For positive integer G use multiplicity \(8G(d+1)\) initially. If there are s records, at most \(2s/[8G(d+1)]\) different labels occur. Discard sources too near any label, losing at most \(4Gs/[8G(d+1)]\). Keep a largest residue class modulo G of the remaining source coordinates on each physical path. Drop all groups of pair and scale now smaller than d, losing at most \(ds/[8G(d+1)]\) of the original records. At least \(s/(2G)\) survive. This uses only distinct sources and the original privacy. One may use logical coordinates for the spacing because physical gaps are at least as long. The parameters G and D here cannot depend on the ensuing order cutoff B unless that dependence is separately justified.

Thus for fixed p,D one can request spacing larger than (3) and keep the repeated-pair conclusion. On this spaced family the indicated preserving comparison is impossible even at arbitrarily large fixed multiplicities. In the general case (2) requires many boundary sites or a large correction cost per active entry in the selected end block.

## A bound on a bare block

Let B be a finite simple square-free 2-connected graph with two prescribed distinct sites x,y such that **all** simple x,y paths have the same length. Write b for the number of bivalent sites of B. Then
\[
                              b\ge4,\qquad |E(B)|\le4b .         \tag{4}
\]

Here is an elementary proof. All sites and edges are on x,y paths, by a cycle through the edge and an added x,y edge, or by the direct edge itself. Decompose any such network into series and parallel parts. At a cutvertex split in series. All edges are on terminal paths, so there is no unused part. Every part inherits constant terminal length by fixing the other choices. In the 2-connected case a direct terminal edge is impossible unless the entire network is just that edge. Take two internally disjoint terminal paths. If the interiors can be joined avoiding x,y, take a shortest joining path between them of positive length a. The two crossed terminal paths using this join have total length larger by \(2a\) than the two original paths, impossible. Thus the components off the ends separate the network into parallel branches. Continue with each branch, retaining the two poles. This proves the claimed decomposition, with the one-edge graph as the base.

Combine consecutive series nodes and consecutive parallel nodes in the expression tree. Each parallel node has at least two children, all series nodes. A single edge could only occur as an alternative to another length-one path, contrary to simplicity. At a series node record the number of consecutive pairs of edge children. Each such pair has a private bivalent joint, never a pole of that node. Let \(\beta\) be the total number of these pairs. If the numbers of parallel and series nodes are p and s, then
\[
                          2p\le s,\qquad s\le p+\beta .
\]
Indeed every series node with no parallel child contributes at least one pair, and all other series nodes can be paid for by different parallel children. At one series node its number of edge children is at most its number of parallel children plus one plus its recorded pairs. All edge leaves occur this way. Therefore \(|E(B)|\le p+s+\beta\le4\beta\le4b\).

The root is parallel. Each of its branches has length at least three since two alternatives of length two give a square. A series branch containing no parallel child then supplies at least two recorded pairs. A branch with a parallel child also supplies at least two, since that child has at least two descendant terminal series nodes. This proves \(b\ge4\).

## Bounding the ordinary edges in one block

Every component of H contains a dyadic by the stated comparison, and a leaf bridge is impossible by minimum degree. Among all components with cutvertices, **at most one leaf block can lack a dyadic**.

* In the first case a leaf block without the exceptional bivalent off its cutvertex is a smaller one-defect comparison. At most one leaf block can contain the exception away from its cutvertex.
* In the unrestricted case, if a leaf block of order s lacks a dyadic, identify its cutvertex with the corresponding site in a disjoint copy. The result is simple of minimum degree at least three and no cycle can use both copies. Hence \(2s-1\ge m_0\). Two such leaf blocks together have at least \(m_0\) sites, since they share at most one. Equality is the only possibility and would require that they meet at one cutvertex and cover H. There could be no other edges, since an edge between the two open sides would bypass the cutvertex and an extra edge within either would belong to its block. This contradicts the dyadic requirement on H.

Choose a leaf block K containing a dyadic and having no physical exception off its cutvertex. In the first case this is done by avoiding a leaf block with such an exception, and in the second case there is no degree exception. A component with cutvertices has at least two leaf blocks. In a component without cutvertices use the whole component for K. Thus K is 2-connected and has all degrees at least three with at most one bivalent. In particular K meets W and some entry is activated there.

Use only the R edges of K and their ends, calling this graph U. Mark the M sites seeing W and any remaining site of degree two in K. The number m of marks is at most \(M+1\). Every unmarked site of U has degree at least three in U.

For each cyclic block B of U, there is a simple path between distinct x,y in B, otherwise outside B, using a W edge of K. Indeed if there is a site of K outside B, take a component of \(K-V(B)\). It has at least two different attachment sites by 2-connectivity. Any such external path has to use W since an entirely ordinary one would enlarge B. If all sites of K lie in B take a single W edge. Now **every** simple x,y path in B closes the chosen path to a simple cycle with the same W data. By condition 1 these x,y paths have equal length. U has no square, so (4) applies.

Construct the incidence forest of U by keeping bridges as ordinary edges and adding one node per cyclic block joined to all its sites. Drop all unmarked site leaves in one step only. Every bivalent of a cyclic block B survives, because it is marked or has a further incidence in the forest. Consequently the remaining degree of a block node is at least b in (4), in particular at least four. No bridge endpoint was dropped. Every remaining forest leaf is marked.

The sum of degrees at block nodes is at most \(2m\). Indeed \(d\le2(d-2)\) there, and the sum of positive degree excess over two in a forest is bounded by the number of leaves. Formula (4) therefore charges at most \(8m\) ordinary edges in cyclic blocks. The number of remaining unmarked sites of forest degree at least three is at most m. The number of unmarked sites of degree two is at most \(2m\), since each has a block incidence. Together with the marks this gives at most \(4m\) remaining sites. The bridges alone form a forest on those sites. Thus
\[
                              |E(U)|\le12(M+1).                   \tag{5}
\]

## Averaging actual cycles and counting inactive entries

Choose a uniform even edge set of K. Each edge occurs with probability one half, by symmetric difference with a circuit through it. For each of the r entry tests which is nonzero on K, its parity is odd with probability one half by symmetric difference with any cycle activating it. Decompose the selected set into edge-disjoint simple cycles. If the whole test is odd on the set, at least one of these cycles activates it. No independence of different test outcomes is required. Summing (1) and taking expectations gives
\[
                     |E(U)|/2\ge Gr/4-\tfrac12\sum_{e\in E(K)}d_e.
\]
This and (5) imply (2).

For the second assertion any piece with an edge in K is contained in K by 2-connectivity. If its entry test is zero throughout K, no other K edge can meet that entry. Otherwise one piece incidence and one other incidence there lie together on a simple cycle of K, by connecting their other ends after deleting the entry. This activates the entry. Thus every inactive piece in K has the unique possible bivalent of K as its entry and occupies both its K incidences. There is at most one such piece. It contributes at most \(p-1\) sites to M, because its entry cannot meet R in K. The r active pieces contribute at most pr sites. Consequently
\[
             M+1\le p(r+1),\qquad \sum_{e\in E(K)}d_e\le D(r+1).
\]
Use (2) and \((r+1)/r\le2\) to get (3).

## Paying for arbitrary cuts across the whole graph

One can also sum the fragment estimate without the 2-connected piece condition. Call a block of H active if it contains a W edge and at least one cycle activating some entry. Every block containing a dyadic is active. Thus every component has an active block by the comparison license. Over active blocks use the following counts.

* Let A count these blocks and let \(r_*\) be the sum of the numbers of entries that some cycle of the respective block activates. One entry can be counted at several blocks.
* Let \(M_*\) count all sites meeting both W and R in H, once per site. Let \(D_*=\sum_{e\in H} d_e\).

Then
\[
            Gr_*\le24(M_*+2A)+2D_*,
       \qquad (G-48)r_*\le24M_*+2D_* .                           \tag{6}
\]
In particular, when \(G>48\), this also bounds the number of different entries tested positively on cycles in the active blocks.

Use the block-cut forest of H, now counting bridges as blocks and adding a node only for each cutvertex besides the block nodes. At most one leaf block can be inactive. Indeed any inactive leaf block lacks a dyadic, so the preceding end-block argument applies in either comparison class. There is no inactive singleton component of this forest. The total degree of the active block nodes in this forest is at most \(2A-1\). Summing degree minus two gives at most \(-2\) overall, the cut nodes have nonnegative excess and the inactive nodes have total excess at least \(-1\).

Within each active block K mark the sites of its ordinary graph U meeting W in K, and all sites of U with degree two in K. The previous forest count gives at most twelve ordinary edges per mark in total, since every unmarked U site still has degree at least three there. All marked noncut sites cost at most \(M_*+1\) in total. Marked cut sites cost at most \(2A-1\) over the blocks, by the forest incidence count. Apply the even-set bound in each active block and sum, using \(A\le r_*\). This proves (6).

## A specific obstruction when the ordinary price is allowed to vary

If condition 1 is dropped while the remaining requirements hold and (3) is exceeded, the end block chosen above contains a cyclic block B of U with either fewer than four bivalents or more than four times as many edges as bivalents. Indeed otherwise the proof of (5) works as written and (3) follows. By (4), **every two distinct sites** of B have at least two different simple path lengths within B. With x,y and the exterior path chosen as in the proof this gives two actual comparison cycles of different lengths with identical W data. Thus the need for changing ordinary prices can be located within a single bare block. Neither of these two cycles is asserted to have dyadic length.

## Scope of the obstruction

This excludes a class of exact order or edge comparisons. It does not rule out a move just because some formal circuit in it has the wrong price. The argument needs the ordinary-price condition on **actual physical cycles** with arbitrary complementary R choices. It also needs (1) on each activated cycle. Access to an unseparated exterior site, a change of internal arrival that absorbs a large length discrepancy, or an alternative price coming from the real exterior can invalidate those hypotheses. The conclusion is not an unconditional exclusion of a repeated-label family.

## Controls

Run `python -B check_physical_turn_limit.py` and compare the [receipt](check_physical_turn_limit.txt). The [finite tests](check_physical_turn_limit.py) inspect square-free blocks through six sites, generated nested series and parallel choices, and block forests with joints and bridges. A separate enumeration checks the active cut-incidence count on trees through seven nodes. The comparison checks enumerate edge partitions on small end blocks and test actual cycle prices and parity activation. The two- and three-triangle examples include six qualifying assignments with a piece whose entry is never activated. These controls exercise the counting implications. They do not certify a graph at a minimum or a general exact lift.
