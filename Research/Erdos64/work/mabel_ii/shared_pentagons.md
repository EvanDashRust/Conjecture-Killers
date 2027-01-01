# Repeated pentagon visits in near-extremal families

1 January 2027 UTC. Apply [the physical smoothing and three-price budget](pentagon_smoothing.md). This gives a strict coefficient improvement with no restriction on which sockets meet short links, long links or direct edges. It includes the case of a positive proportion of direct connections, which can have no individual adjustment.

## 1. Result

Keep the notation of [the finite budget](pentagon_smoothing.md#2-a-finite-three-price-budget), with \(p>0\). Put \(\delta=2^{-33554442}\). Then any dyadic-free assembly satisfies
\[
             \boxed{\quad 2b+3o+6Z>(3+\delta)p.\quad}            \tag{1}
\]
In particular, with a complete pairing and no direct edges, strictly more than \((1/5+\delta/15)\) of the links must be short. The finite additive improvement in the other bound is useful even when the coefficient gain here is tiny. These are necessary conditions, not an exclusion of every mixed pairing.

For the proof suppose \(2b+3o+6Z\le(3+\delta)p\). The rank is positive, since \(b\le(3+\delta)p/2\). From [the top-degree family (5)](pentagon_smoothing.md#2-a-finite-three-price-budget), choose F with
\[
                      6(M-\ell(F))+A(F)\le \delta p .
\]
Put \(\alpha=2^{-33554432}\). Keep just those circuits C in F with \(a=A_C\le\alpha j\), where \(j=|C|\). They are the parents. Their total length J satisfies
\[
                       M-J\le\delta p/\alpha=p/1024 .             \tag{2}
\]
Every parent is simple, with \(j\ge1/\alpha\) and
\[
                              z(C)\le(2+\alpha)j/3.
\]
A site in the quotient belongs to at most two parents, by degree at most five. Thus there are at least \(J-p\) common sites of different parents, called contacts. These are actual coincident vertices in the quotient. They have no separate price as connecting edges.

Orient the parents. A contact is good if on **each** of its two parents every nonempty forward segment of k edges from it, up to that parent's length, has charge at most \(3k/4\). At most \(4Z/3\) contacts fail this test. Indeed scan repeated cyclic lists of charges, jumping over a witnessing segment at each failed start. Pay the lengths of the disjoint jumps by \(4/3\) times the charge of the repeated list plus a final period, and pass to the limit in the number of periods. The parent's edges are used by no other parent. Therefore the good contact count is at least
\[
 \begin{split}
     J-p-4Z/3
        &\ge p-p/1024-(b-o)/2-\tfrac29((3+\delta)p-2b-3o)\\
        &>p/5 ,
 \end{split}
\]
using \(b\le(3+\delta)p/2\). We show that there cannot be this many.

## 2. Occupied sector pairs

Use dyadic scales R as in [the triangle-sector argument](triangle_gap.md#3-how-many-different-pairs-of-sectors-can-occur), assigning each good contact to the smaller parent order in \([R,2R)\). Break ties consistently. In particular \(R\ge1/(2\alpha)\). On each parent of order at least R split the sites into consecutive sectors of at most \(\lfloor R/10000\rfloor\) sites, using at most \(20000j/R\) sectors. For any chosen subfamily with total length T, the number of occupied sector pairs in it at this scale is at most
\[
                                2^{48} T/R .                     \tag{3}
\]

Keep one contact per occupied pair. Retain each parent as red or blue independently with probability one half for each color. Require the smaller parent red and the other blue. On the active red parents of order in \([R,2R)\), allow one sector chosen uniformly at random. Thus a contact survives with probability at least \(1/160000\). Form a simple bipartite graph on active red parents and blue sectors, of order at most \(20001T/R\).

Suppose a simple cycle has \(k\ge10000\) red parents. At a blue sector take its short interval between its two recorded contacts. At a red parent use either the short sector interval or the complementary long arc. For **every** choice we have a connected even edge set X. Indeed the traversal uses no edge twice. Each parent is either red with one visit, or blue with visits in disjoint sectors. Distinct parents have disjoint edges. Intersections at further quotient sites can create double visits, which are permitted by (4) of [the smoothing proof](pentagon_smoothing.md#2-a-finite-three-price-budget). Write
\[
          L(X)=7\ell-2z(X)-r,\qquad U(X)=10\ell-3z(X)-4r,
\]
where r counts double visits and \(\ell=|X|\). In particular \(r\le\ell/2\). Changing e edges in symmetric difference changes r by at most \(2e\).

Turn on the red long choices successively. With \(i\ge\lceil k/100\rceil\) on, the long portions have length at least \(0.9iR\), at most \(2iR\), and charge at most 0.7 times their length. All short portions have total length at most \(2kR/10000\). Thus \(z(X)\le0.8\ell\). The required connector width is present, and
\[
                  U(X)-L(X)\ge0.7\ell,\qquad U(X)\ge 2\ell .
\]
In fact the latter bound here can use \(5\ell\) by the charge estimate. Each change affects at most \(2R\) edges. The lower endpoint changes by at most \(18R\), using per-edge contributions between three and seven before subtracting r. Consecutive intervals therefore intersect since the widths exceed \(60R\). The first low is at most
\(7(2\lceil k/100\rceil R+2kR/10000)<0.2 kR\), and the last high at least \(4 kR\). Some interval hits a power. Every such interval consists of **simple physical cycles** by smoothing. The projected cycle is impossible. The longest path endpoint bound now gives fewer than 20000 edges per vertex in the simple projection, proving (3) by expectation since \(20000\cdot160000\cdot20001<2^{48}\).

## 3. Multiplicity for comparable orders

First treat pairs with larger parent order below \(256R\). Fix an occupied sector pair and write its good contact records as positions \((x,y)\), x in the smaller parent C and y in the other. Each position appears once in each list. For different records use distances \(l=|x-x'|\), \(u=|y-y'|\).

Replace the short segment of l edges in C by the segment of u edges in the other sector. These meet at both endpoints, and their parent edges are disjoint. The resulting connected even support has at most u double visits, and its connector-width test holds since all but at most \(R/10000\) edges of C remain. Its lower price is at most \(L(C)+7u<8D_C\), using the width \(3j-z(C)\) of C and its gap \(a=8D_C-U(C)>0\). The inserted segment has charge at most \(3u/4\) by the forward test at its first endpoint on its own parent. Hence the new upper price is at least
\[
                       U(C)-10l+(10-9/4-4)u .
\]
Avoidance of \(8D_C\) forces
\[
                               u\le4l+a .                         \tag{4}
\]

Now take **both short segments**. The connected even support X has at most \(\min(l,u)\) double visits, \(z(X)\le3(l+u)/4\), and connector width \(2(l+u)-z(X)\ge2\). Thus its guaranteed interval has width at least \(3(l+u)/4\), and in particular at least \(l/4\).

Here is a quantitative spacing bound, with \(\nu=2^{-19}\). In any sublist take the least first coordinate \(x_0\) as reference. The upper prices \(B(x)=U(X)\) of the two-short-segment supports against this reference are at most \(10(5|x-x_0|+a)\) by (4). Set \(B(x_0)=0\). At consecutive records they differ by at most \(18(5\Delta x+a)\). Indeed the symmetric difference of the two first segments has \(\Delta x\) edges, and that of the other two has \(|y-y'|\) even if the direction changes. Use the bound on the change in r in §2.

For a sublist of span \(d\ge2^{18}a\), the last upper price is at least d. At the first crossing of the largest power at most d, one has \(x-x_0\ge d/128\). The low price exceeds that power, so this increase exceeds \(d/512\). The intervening gap in x must exceed \(d/65536\). Split at that gap. The two child lengths, counting sites with endpoints, total at most \((1-2^{-17})(d+1)\). The [spacing induction](triangle_gap.md#2-a-spacing-test-on-two-disjoint-sectors) gives at most
\[
                     (2^{19}a)^\nu R^{1-\nu}
                               \le (2^{20}\alpha)^\nu R
\]
records per sector pair, since \(2^\nu(1-2^{-17})^{1-\nu}<1\). Apply (3) within parent orders \([R,256R)\) and sum over scales. Each parent is counted at most eight times. This gives at most \(2^{52}(2^{20}\alpha)^\nu p<p/100\) such contacts, using \(J\le2p\).

## 4. Multiplicity for separated orders

The remaining pairs have larger order at least \(256R\). By (3) over all parents and \(\sum_R1/R\le4\alpha\), those occupied just once contribute at most \(2^{51}\alpha p\) contacts.

For all other pairs keep a bipartition into donors and receivers retaining at least one quarter of their contacts with the smaller parent a donor. Take such pairs in decreasing R. Accept one if its donor has not been used and its receiver sector is disjoint from earlier accepted sectors on that receiver. As in [the separated scale count](triangle_gap.md#4-contacts-at-comparable-and-separated-scales), each acceptance at R pays at most \(5R\) contacts. Those conflicting on its donor occupy at most \(2R\) sites, and all receiver conflicts together use at most \(3R\) sites. Each site is a contact with just one other parent.

On a fixed receiver use the long donor segment between two chosen contacts to replace the short receiver segment. For any sublist this gives a connected even support. Each donor is used once and different replacements have disjoint sets of deleted receiver edges. When adding x donor edges and removing y receiver edges, \(x\ge0.99R,\ x\le2R,\ y\le R/10000\). The number of double visits increases by at most x since the two endpoints retain their degrees and only new interior sites can raise it. It drops by at most y for the symmetric reason. The donor segment has charge at most \(0.7x\), so the upper endpoint increases by at least
\[
                              (10-2.1-4)x-10y>2R
\]
and by at most \(21R\). At every stage the charge is at most 0.8 times the current support length, since the deleted segments together have length at most \(1/9000\) times the inserted length. Hence (4) of the smoothing proof applies, with width at least 0.7 times the current length. If the total upper increase reaches the initial receiver gap, stop at the first crossing. Its overshoot is at most \(21/256\) times the original length and therefore strictly less than the available width. This produces the dyadic, impossible.

Consequently the sum of R over the accepted pairs is at most the sum of the original gaps, at most \(\delta p\). All the separated multiplicities cost at most \(20\delta p\). Together with §3 and the singleton pairs this contradicts the lower bound \(p/5\) on good contacts.

Smoothing may choose different turns after different replacements. Only the intervals on individual connected supports were used to make the exact length test. The proof does not assert that the same physical pairing works for all choices.
