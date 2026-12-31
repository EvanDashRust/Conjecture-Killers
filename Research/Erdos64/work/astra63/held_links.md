# Rerouting through separated intervals by binary parity

31 December 2026 UTC. Finite graph arguments with prescribed path ends and no order comparison. Motivated by the independent-domination and interlacing strategy in [*Long cycles in Hamiltonian graphs*, Proposition 2.2 and Lemma 3.1](https://arxiv.org/pdf/1709.04895#page=4). Here the held links must **all** remain, including the location of both path ends. We first give a direct determinant proof in this setting.

## 1. A closed tour of held links

Arrange m sites around a circle, \(m\ge2\), with one held link between each consecutive pair. For two sites use both parallel links. Each link has two named ends. Each end either stays at its original site or moves to one specified different site. A prescribed subset of the ends may have no move. We assume either at most one end has no move, or both ends of one fixed link have no move and every other end has a move.

Then there is a nontrivial simultaneous choice of ends making the held links one cycle through the m sites, allowing a digon in the two-site case. In fact the number of choices is even.

Use independent binary choice bits for all available end moves. Modulo two the incidence matrix of the links is affine in these bits, with a loop column zero. Requiring even degrees gives at most \(m-1\) independent affine equations since the degree sum is even. Their solution space contains the initial placement and has dimension at least m, or at least \(m-1\) in the fixed-link case.

Delete one row and a single column, deleting a **different** column than the fixed link if present. The resulting determinant over the binary field indicates that the retained links form a spanning tree. Indeed a cycle gives dependent columns and a tree works by successive deletion of leaves. Under even degrees this determinant is one exactly when all m links form the required cycle. Connectivity gives m positive even degrees summing to \(2m\), and conversely any deletion from a cycle gives such a tree.

The determinant has degree at most \(m-1\) in the choice bits, and at most \(m-2\) with the fixed link retained. Its restriction to the solution space still has degree below the dimension. Thus its sum over this space is zero: each monomial misses a free coordinate in any affine parametrization. The initial placement contributes one, proving the claim. No condition is imposed on the number of moves with one destination.

## 2. A gap and a family of short links

Take any simple s,t path P of length N. Suppose a positive saving less than g is impossible by any simple s,t path in the graph, with integral \(1\le g\le N\). A P-ear has different tips on P and otherwise misses P and its edges. Its span is the distance of its tips along P. Fix an integer \(r\ge1\). Suppose

> Every subpath of P of r edges contains a tip of an ear of length at most r and span greater than its length.

Call these ears short. Each has span at least g plus its price by direct substitution. Suppose \(g>10^6 r\). Let k count a maximal list of short ears with pairwise disjoint open interiors and every two tips, including tips on different ears, at P-distance greater than \(10r\). Then
\[
                             g\le10^6 k^2 r.                   \tag{1}
\]

Indeed \(k\ge1\). Suppose the reverse strict inequality. Put \(D=1000kr\). Group the \(2k\) tips in order along P, making a new group when the next gap exceeds D. Each group's central interval spans at most \(2kD\). Enlarge by \(10r\) on each side, stopping at the physical ends. If the first original tip is within D of s include the entire initial segment up to it in its enlarged interval. Do likewise at t. Call these enlarged intervals the hubs. They are disjoint and there are at least two since no hub can contain the two original tips of any listed ear.

On each side of each hub except a side already at a path end, choose a single port on P at distance between \(3r\) and \(D/3\) outward from the hub, and an ear to **another** hub of price at most \(2r\). All those arms can have disjoint open interiors, as follows.

On that flank take at least \(4k+1\) candidate tips separated by more than \(6r\), by choosing one in each of that many disjoint r-edge source intervals with starting points \(9r\) apart. There is room since \(3r+36kr+r<D/3\). The tips miss the enlarged intervals. If a candidate's short ear ends within \(10r\) of a listed tip, it already leads to another hub by its span. Otherwise it must meet the open interior of a listed ear, by maximality. Follow it to a first such hit and then follow the listed ear to an end outside the source hub. This is simple, costs at most \(2r\) and is private off P. The chosen listed ear has at least one end outside the source hub.

Each arm already chosen on a different flank can intersect internally at most one candidate arm of this flank. Otherwise the two tips could be joined off P by a walk, and hence a simple ear, costing at most \(6r\), using the old arm between the two hits. Their separation is greater than \(6r\) and less than g, impossible. There are at most \(4k\) flanks. This proves the simultaneous selection. Coincidence of **landing sites** in one hub is permitted.

Close P by a formal t,s link. The held links are the portions between consecutive outward ports, including the portion containing the formal link across the ends of P. At a hub reaching an end of P, the corresponding end of this last link stays fixed at that terminal. Every other end has the choice either to go into the incident hub along P or to use its own arm to a new hub. Apply §1. In the chosen tour each hub joins its two assigned contact positions by the subinterval between them, possibly empty. The received portions are edge-disjoint and disjoint off their indicated ends, since every hub is used once, all flank portions are separate, and the open arms are private. Removing the formal link yields a genuine simple s,t path.

At least one moving end bypasses a flank of at least \(3r\) at a price at most \(2r\). All stationary flanks cost their old lengths and the new hub segments use at most the original hub lengths. Thus the saving is positive. It is at most the total length of the hubs and flanks, bounded by
\[
             2k D+40kr+2D+4kD/3<10^6 k^2r<g.
\]
This proves (1).

## 3. Few disjoint interlacings

For the list in §2 put \(J=\lceil 10(N+1)/g\rceil\). There is a sublist of size at least
\[
                            k-2 J^4                              \tag{2}
\]
whose intervals on P are laminar (disjoint or nested). Indeed divide P into J consecutive bins as evenly as possible, each of diameter at most \(g/10\). Two ears with their earlier tips in one common bin and later tips in another common bin cannot interlace. Otherwise reverse the middle using both ears in place of the two extreme gaps. Those gaps each exceed \(10r\), yet total at most \(g/5\). The price of the two ears is at most \(2r\). This would give a prohibited saving.

Take a matching of interlacing pairs of ears. Write each pair in position order as \(a,b,c,d\), with ears ac and bd. Two pairs cannot have the same ordered four bin indices. If so the two ac ears across pairs have their ends in opposite orders by the preceding comparison. So do the two bd ears. Number the first pair's tips 0,1,2,3 and the other's 4,5,6,7. Up to interchanging pairs the possible orders are exactly
\[
 01456273,\quad01456723,\quad04156273,\quad04156723,\quad04516237,\quad04561237 .
\]
These follow by merging two increasing lists with those two order reversals. Delete the first, third, fifth and seventh gaps of the combined order and insert the four ears. In each displayed order this gives a **single** path with the original ends. To check, begin at the first entry, use its ear (the tip whose name differs in the binary two's place), and then take the retained gap, repeating up to the last entry. Every ear is used. Each bin contained an even number of the eight tips, so all four deleted gaps are within bins. Each exceeds \(10r\), and their sum is at most \(4g/10\). This too would be a prohibited saving.

Thus the matching has size at most \(J^4\). Removing the ears of a maximal one proves (2). The calculation does not require any other endpoints of the original graph to be unused, only privacy of the listed ears.

If \(g^9/(rN^8)\to\infty\), there are consequently \(\Omega(\sqrt{g/r})\) mutually separated, private, noncrossing short ears on P. Even when the endpoints of other available ears repeat arbitrarily often, this list has **all** endpoints different. Some one interior point of P has a nested stack of
\[
                    \Omega\left(\frac gN\sqrt{g/r}\right)
\]
such ears over it, by summing the covered lengths of the intervals. One can take a point strictly inside a P edge. If P is divided into \(O(N/g)\) bins of diameter at most \(g/10\), at least \(\Omega((g/N)^2\sqrt{g/r})\) nested ears have the same pair of end bins, by a separate pigeonhole count.

## 4. Controls

The [finite check](check_held_links.py) and [receipt](check_held_links.txt) compare the parity with literal tours, enumerate the two interlacing-pair orders and check the finite cluster margins. They do not certify a length bound in the absence of the short-ear premise. A laminar tower of arbitrary long links alone gives no contradiction: when the starting path goes along one rail and returns on the other, it need not permit more than one of the nested links on a single path between its prescribed ends.
