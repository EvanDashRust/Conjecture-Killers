# A dyadic from a dense set of contacts on a shortest path

29 December 2026 UTC. This is a written finite estimate for a second trail in arbitrary contact order. It uses **dominance of one coordinate**, available from a shortest path with the turn charges below. It does not assign the same role to the two rails of an arbitrary permutation. The case of many different short contact trails requires further work.

## A metric estimate

Consider \(m\ge2\) positions \(0\le y_1<\cdots <y_m<N\), with successive gaps at least one and \(N\) a power of two. Let \(x_1,\ldots,x_m\) be real values in arbitrary order, with
\[
                       |x_i-x_j|\le |y_i-y_j|+A
\]
for a real \(A\ge 1\). Write \(d_{ij}=y_j-y_i+|x_j-x_i|\) for \(i<j\). Assume that for each pair with \(j-i\ge A\) an available test includes every even integer within \((j-i)/8\) of some real \(r_{ij}\) with \(|r_{ij}-d_{ij}|\le A\). Different pairs can use different tests. They need not be simultaneously realizable. Within one test the even integers must be genuine options.

If no test includes a power of two of size at least four, then
\[
                  \log_2 N=O\left(\log_2(2A)+
                           \big(\log_2(2N/m)\big)^2\right).       \tag{1}
\]
The constants are absolute. In particular an arbitrarily falling and rising sequence of the \(x_i\)'s is allowed. This uses a slope estimate in addition to the endpoint-discard idea of [Pass 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md).

### Proof

Interpolate on \([0,N]\) by the 1-Lipschitz function
\[
                            x(y)=\min_i (x_i+|y-y_i|).
\]
At each marked position it differs from its prescribed value by at most \(A\). For \(u<v\) put
\[
   d(u,v)=v-u+|x(v)-x(u)|
         =\max_{\sigma=\pm1} (g_\sigma(v)-g_\sigma(u)),
     \qquad g_\sigma(t)=t+\sigma x(t).
\]
Both \(g_\sigma\) are nondecreasing and 2-Lipschitz, so changing two arguments by at most \(t\) changes \(d\) by at most \(4t\).

Put \(\rho=m/N\), \(l=\log_2 N\), and choose the largest dyadic reciprocal
\[
                    \epsilon\le \rho/(10^5 l).
\]
In a parent interval \(I\) of length \(4P\), use \(4/\epsilon\) equal consecutive children of length \(t=\epsilon P\). All intervals for assigning marks are half-open. Refine whenever \(t\ge 2A\); then \(P\) is a power of two greater than four. To each interval \(I\) assign the quantity
\[
              C(I)=|I|(2-s_I^2),\qquad
              s_I=\frac{x(\sup I)-x(\inf I)}{|I|}.
\]
In particular \(|I|\le C(I)\le2|I|\). For all its children \(J\) we have exactly
\[
                     C(I)-\sum_J C(J)=\sum_J |J|(s_J-s_I)^2.
\]
Call a child bad if \(|s_J-s_I|>1/32\). If at least a fraction \(1/128\) of children are bad, the total child quantity drops by at least the fraction \(1/(256\cdot32^2)\) of the parent's, even before counting empty children.

Otherwise take the good children of the first quarter of \(I\). For each left endpoint \(u\) of one of these children choose a \(v\in I\) solving \(d(u,v)=P\) by continuity. Every such \(v\) is between \(u+P/2\) and \(u+P\). Pair the child of \(u\) with the child containing \(v\). Record an attaining sign \(\sigma\). We claim that for each such source child \(J\)
\[
                        g_\sigma(\sup J)-g_\sigma(\inf J)\ \ge t/5 .
\]
When \(|s_I|\le3/4\) either sign works by goodness. When \(|s_I|>3/4\) the sign of \(x(v)-x(u)\) agrees with \(s_I\). In fact summing the errors on good whole children, bad whole children and at most two partial children gives
\[
 |x(v)-x(u)-s_I(v-u)|
            \le (v-u)/32 + 2(4P/128) +4t < (v-u)/2.
\]
Thus the attaining sign is the one with large growth on the good source child, proving the claim.

For a fixed target child and fixed attaining sign, the source values \(g_\sigma(u)=g_\sigma(v)-P\) lie in an interval of width \(2t\). They increase by at least \(t/5\) from one such source to the next in order. At most eleven sources per sign map to this target. There are at least \(1/(2\epsilon)\) source children, each in just one source role. The resulting undirected pairs have maximum degree at most 23 and no loops, and no reversed pair occurs since \(u<v\). A greedy matching gives at least \(1/(100\epsilon)\) disjoint child pairs.

Before testing these pairs, discard the last \(\lceil100t\rceil\) currently retained candidates per subinterval of length \(P/4\) in \(I\), or all if fewer. In a matched child pair any two surviving marks \(y_i<y_j\) are farther apart than \(P/4\). There are at least \(\lceil100t\rceil\) original marks after \(y_i\) in its coarse subinterval, all before \(y_j\). Also
\[
                         |r_{ij}-P|\le 3A+4t < (j-i)/8 .
\]
Thus at least one child of each matched pair is empty of surviving marks. Its missing quantity is at least \(t\), giving a constant fractional drop in this case too.

Iterate on children with surviving marks. At each level the total number discarded over all parents is at most \(404\epsilon N\), since each parent discards at most \(16\cdot101t\). There are at most \(l\) levels, so at least \(m/2\) marks survive. Every terminal cell has integer length at least one, and contains at most its length many marks by spacing. Thus after \(J\) rounds
\[
                   m/2\le 2N(1-c)^J
\]
for an absolute \(c>0\), proving \(J=O(\log_2(2/\rho))\). The common scale ratio each round is \(4/\epsilon\). The next child length would be less than \(2A\), so
\[
 \log_2 N\le \log_2(2A)+(J+1)\log_2(4/\epsilon)
       \le \log_2(2A)+O(r(r+\log_2(2l))),\qquad r=\log_2(2/\rho).
\]
Using \(r\log_2(2l)\le(r^2+\log_2^2(2l))/2\) and absorbing the absolute multiple of \(\log_2^2(2l)=o(l)\) for large \(l\) proves (1).

## Independent prices for two passages through a flexible site

Use the [flexible-site hypothesis and scales](FlexibleSites.md). In its second alternative, with the first alternative excluded at a sufficiently large fixed loss exponent, one can require a stronger property. For **each** prescribed perfect matching of the four ports both paths have their own four choices \(A,B,C,D\) with \(B-A+D-C=2\). Every choice on one path is disjoint from every choice on the other. In this paragraph a single path price means its own price, without any contribution from the other path.

To see this, split the retained cheap monochromatic rungs into 200 rank intervals on each side, with counts differing by at most one there. A fixed fraction survive in cells with at least \(m/(2\cdot200^2)\) of the \(m\) rungs. Greedily taking cells with disjoint rank intervals on both axes gives at least 25 cells for large \(m\), since each choice costs at most \(2\lceil m/200\rceil\) rungs. By the elementary monotone subsequence theorem five such cells can be put in the same order after reversing the second axis if necessary. All fixed-factor restrictions still meet the size threshold in the pivot proof, including after omitting contacts at boundary ports.

In this orientation each cell admits a two-path through swap in which one of the two entering tracks is fixed and the other has the four alternatives with the two-role equation. This is exactly the pivot construction. At least three of the five cells have the same entering rail for the varying track. To realize the straight pairing, use two such swaps in succession. The two original entering paths exchange sides at the first swap, so each has variation at one of these two cells, independently. For the swapped pairing append the third swap at fixed choices. For the two end caps take a single path with the three-crossing alternatives between the two left ports of an early cell and another such path between the right ports of a later cell. Extend the paths along the unused outer rail sections. This uses the single-pair calculation from the same note, applied with appropriate rail orientations. The fixed color parity holds for each individual baseline path. Every choice has cost at most \(20b\) for large \(L\). Reversing the naming of a rail only permutes the three perfect matchings.

A designated single passage may use the family on its own pair in the unique perfect matching containing that pair. Thus every unordered pair of ports has a fixed family, always compatible with the family on the complementary pair. Give it reference charge \((A+C+1)/2\). The pairing calculation in [flexible sites](FlexibleSites.md#compression-parity-and-a-stable-reference-length) now works on the multiset of **passages** separately, even if two are at the same site. In particular there is an absolute \(C_1\) such that any one prescribed Euler tour with at least \(C_1 b^5\) passages has every price within one quarter the passage count of its total reference, in the parity given by the port colors. There is no need here to minimize over different Euler tours.

## Geodesics in the compressed graph

Use a compressed graph of these sites, with gaps joining disjoint ports, of degree at most four and with all gap bits zero as in the global two-rail parity choice. Permit subgraphs, so even degree is **not** required in the ambient graph. Suppose every gap has fixed length at least \(100b\). For a long family on two rails this spacing can be obtained by simple thinning. When taking a site exclude the sites whose rail portions are within \(100b\) along either rail. There are \(O(b)\) exclusions by disjointness and positive integer steps. Skipped sites revert to the two straight rails at their original choices, and all gap bits remain zero.

Use gap lengths and reference charges per internal turn as the cost of a walk. Endpoints have no turn charge. A shortest walk between two distinct sites can be taken simple. Removing a subwalk between two equal sites costs at least one gap and replaces at most one turn by a new one of charge at most \(21b\). If the two remaining incidences are the same edge, instead remove that whole immediate reversal too, continuing until the splice has distinct incidences or is at a path end. All removed charges are nonnegative. In particular comparisons with arbitrary walks using valid turns are legitimate.

Let \(P\) be such a shortest path, and \(T\) any trail edge-disjoint from \(P\). Order the distinct sites common to their interiors along \(T\). Disregard the ends of \(T\) even if encountered again. An internal common site occurs just once on \(T\), since two visits in addition to the two incident path edges would exceed degree four. If \(T\) is closed, cut it at one site, omitting that site from the list. Define \(y_i\) by the cumulative gap and turn prices up to arrival at contact \(i\) on \(T\), and \(x_i\) by the same rule in one orientation of \(P\). There is a uniform estimate
\[
                     |x_i-x_j|\le y_j-y_i+100b
                       \qquad (i<j).                            \tag{2}
\]
Indeed replace the segment of \(P\) by the indicated portion of \(T\) in the required direction. The entering and leaving turns may change by at most \(21b\) each, and using arrival coordinates changes endpoint conventions by at most \(21b\) per rail. Interior costs are unchanged by reversal. Shortestness gives (2).

For each two contacts use the corresponding portions of \(P\) and \(T\) as one closed trail. All edges are distinct. Any extra intersections at sites use two prescribed complementary turns. Even if a site is seen twice on the selected portion of \(T\), the complementary choices there remain simultaneous. The closed trail reference differs from \(y_j-y_i+|x_i-x_j|\) by at most \(100b\) from endpoint conventions and turns. Its number of passages is at least \(j-i\). Its lift is one actual simple cycle, with the reference interval of even prices just proved. The metric estimate with \(A=C_2b^5\), \(C_2\) sufficiently large, therefore applies. For \(m\) internal contacts and \(N\) the least power of two above the total reference length of \(T\), either there is a true dyadic or
\[
                        \log_2 N=O\left(\log_2(2b)
                                   +\log_2^2(2N/m)\right).       \tag{3}
\]
For at most one contact the estimate is unnecessary.

The same estimate, with \(A\) increased by \(O(F)\), holds when the contacts are joined to their **distinct** positions on \(P,T\) by paths of reference length at most \(F\) with private open supports, whose edges avoid both trails. Require that each two-contact closure is a valid closed trail. The shortest-path comparison and reference total then have just two extra endpoint paths and boundedly many changed turns. This version does not allow using the two copies of an edge in a doubled-tree walk as disjoint paths.

One immediate consequence concerns a graph of even degrees except possibly \(d\) sites. After deleting the edges of \(P\), each nontrivial remaining component has an Euler tour or decomposes into open trails by pairing its odd sites and adding temporary edges, then deleting those edges. There are at most \(d+2\) odd sites overall. In particular all but \(O(d+1)\) of the nontrivial components have just one closed trail in this decomposition. Formula (3) applies to each trail. It does not turn several trails in different components into one physical route. Many components with few contacts apiece remain a separate possibility.

[Finite controls](check_geodesic_contacts.py) exercise the slope estimate and the matching construction on piecewise linear curves, including large folds. [Receipt](check_geodesic_contacts.txt). The asymptotic density statement is a written proof.
