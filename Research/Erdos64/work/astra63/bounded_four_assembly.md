# Linear loss in a family of bounded four-edge shores

**Theorem.** In a finite connected simple dyadic-free host take disjoint connected induced pieces, each with four distinct ports of internal degree two, one exterior edge at each, and all other sites cubic with no exterior edges. Let the integer P be at least four and bound their orders. Suppose

1. for every set S of at least two sites of a single piece, \(3|S|-2|E(S)|\ge4\), where \(E(S)\) denotes all induced edges, and
2. every nonempty proper subfamily of any one connected component of the piece adjacency graph has at least four edges leaving its union in the physical host.

If U is the union of the pieces and z is the number of edges leaving U, then
\[
                            |U|\le C(P)(1+z).                 \tag{1}
\]
Here C(P) is explicit below. It depends only on P, with \(\log C(P)=O(P)\). No comparison minimum, expansion or large-girth hypothesis is used.

For example in a cyclically four-edge-connected cubic host, any disjoint family of cyclic four-edge shores satisfies the hypotheses. More generally condition 2 holds in a 3-edge-connected host because the number of seams leaving a subfamily is even. For the eligible four-shores inside a minimum-cardinality core of [Vivian's Pass 250](https://github.com/EvanDashRust/Conjecture-Killers/blob/23b66f38ba98925a542cf486609db957cef715ff/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-250.md), see the application below.

This gives a finite obstruction to amplification by fixed four-port pieces, including rings or chains where large simple cycles of a quotient need not have the correct parity. We use the [strict four-port margin](four_shore_margin.md), the [paired-passage gcd](paired_shore.md), and the [one- or two-step lemma](fixed_two_spare_step.md). The two new local graph calculations are in those first two notes.

## Sums along a chain

Here is a separate conclusion for two-edge seams. It requires only the hypotheses of the paired-passage theorem on the individual pieces. Take a sequence of vertex-disjoint four-poles of orders at most P, with two left and two right ports each. Across each seam join both right ports to the next two left ports by a matching, in either order. Other attachments away from the indicated paths can be ignored. Write
\[
             C_0=8P^2,\qquad M(P)=32 P C_0 .
\]
At \(M(P)\) pieces or more there is a simple dyadic cycle in the sequence, with no condition at the far ends.

First, for \(k\ge C_0\) menus of nonnegative integer increments, each containing zero, each with positive maximum at most P and gcd one or two, **all even totals in** \([C_0,k-C_0]\) occur. Some maximum q occurs at least \(8P\) times. Reserve \(3P\) such menus. Starting at the zero residue modulo q, add any unreserved menu strictly enlarging the set of attainable residues, until none does. At most \(q-1\) additions occur. Unused menus remain. For any one of the still unused menus, translation by each of its elements maps the residue set into itself, hence onto itself. Its increments generate a subgroup containing two, so the residue set contains the class of every even integer. Each such class therefore has a representative between zero and \((q-1)P\). Adding zero or q independently at the reserved menus gives every even value between \((q-1)P\) and \(3Pq\). Its even range, rounding the ends inward, has width at least \(2P\). Now take the remaining maxima as optional increments, pairing odd ones and dropping at most one. Each resulting jump is even and at most \(2P\), so no holes occur among the even totals. Relative to the sum of all maxima the upper loss is at most \((q-1)P+P+1<C_0\). The lower loss is smaller than \(C_0\) and the sum of maxima is at least k. This proves the claim.

In piece i let \(t_i\) be the least total over pairs of disjoint crossing paths. Set \(c_i=t_i+2\), so \(4\le c_i\le P\). The increments over \(t_i\) are eligible menus by the paired-passage theorem. Fix a minimum pair and a path joining its two tracks, meeting them only at its ends. Joining the two left portions by this path or the two right portions by it gives single passages at the two ends. These are alternatives used at different ends of an interval of pieces. Let their prices **including one seam edge apiece** be \(b_i\) on the left and \(a_i\) on the right. Then both lie in \([2,P]\) and
\[
                   a_i+b_i\equiv c_i\pmod2 .
\]
For \(i<j\) their baseline cycle total is
\[
     A_{ij}=a_i+b_j+\sum_{i<h<j} c_h .
\]
Every choice of an increment in each interior piece is valid. Two disjoint tracks continue across the chain with any changes of order. The single passages at i and j join them into **one** simple cycle.

Write \(S_j=\sum_{h\le j}c_h\) and color each position by \(S_j-a_j\pmod2\). Then \(A_{ij}\) is even when i and j have equal colors. Take D the least power at least \(8PC_0\), so \(D<16PC_0\). Start at the first site and twice advance to the first site at which the increase of S is at least \(D-2C_0\). There is ample room since each increase is less than \(D-2C_0+P\) and every step adds at least four. Two of these three sites have the same color. Denote them by i,j and their number of advances by l, either one or two.

Since \(A_{ij}=S_j-S_i+a_i+b_j-c_j\), the difference between \(A_{ij}\) and \(S_j-S_i\) has magnitude at most \(2P\). Thus \(lD-A_{ij}\) is even and lies between \(C_0\) and \(5C_0\). The interval contains at least \((D-2C_0)/P-1\ge6C_0\) interior pieces. The sum lemma fills this price, giving D or \(2D\). This argument is independent of any unpaired single-turn detour estimate.

## A long simple cycle of the right parity

Return to the hypotheses of (1). The logical graph Q has one vertex per piece and one edge for each physical edge between them. It can have parallel edges and has no loops. At a simple logical cycle, choose one internal path between the two indicated ports of each visited piece. These choices are independent and always form one simple physical cycle. Include a unit for the outgoing edge in each price. For a cycle of k sites write A for the sum of the minimum prices and V for the sum of the maximum prices. By the strict margin,
\[
            V\ge14k,\qquad V-2A\ge V/19.
\]

If \(k\ge H=44P\) and any choice has even total, a dyadic is attainable. Indeed a 2-connected nonbipartite piece has paths of both parities between any two different sites. Use disjoint approaches to different sites of an odd cycle and either arc, allowing trivial approaches. If any such piece occurs, hold one out for parity correction. Among the others reserve P sites with smallest maximum prices. Each has a pair of paths differing by one or two by the one- or two-step lemma. On all unreserved sites initially use minimum prices, choosing the held site if necessary to make the sum at the cheaper reserved choices even. With no held site all pieces are bipartite and that sum is already even.

If there is a unit change, the reserved choices supply a full interval of width at least P. Any remaining optional jump to a maximum has size at most P. Otherwise the reserved choices give an even run of width \(2P\). Pair odd jumps from minima to maxima at the remaining sites, dropping at most one, to extend the run without holes of its parity. This yields all even values in an interval \([A+u,V-v]\), with
\[
             u+v\le PV/(k-1)+2P,\qquad 2(u+v)\le V/19 .
\]
The loss charges the maximum prices of all reserved sites, plus one held and one dropped site. The last inequality follows from \(k\ge44P\), \(P\ge4\), and \(V\ge14k\), using \(2(4/175+1/308)\le1/19\). The upper endpoint is at least twice the lower, so there is a power of two in the interval.

Give each logical incidence the binary color of its port in its piece when the piece is bipartite. Else give arbitrary bits. Give a logical edge sign equal to one plus its two end bits modulo two. A simple logical cycle of sign sum zero, called balanced, always has some even physical realization. Thus every balanced simple cycle has fewer than H sites. This alone need not bound a signed 2-connected multigraph. The chain argument will deal with the possible long unbalanced cycles.

## Merging several pieces

Put \(d_Q(S)=4|S|-2|E_Q(S)|\) for a set of logical vertices. This counts all physical edges leaving the union, including contacts to the exterior of Q. Condition 2 says \(d_Q(S)\ge4\) for proper nonempty subsets of a connected component.

Suppose A is a proper set of vertices in one such component, and \(d_Q(A)=4\). The corresponding physical union itself satisfies the hypotheses of the strict four-port margin. Its four leaving edges have distinct interior sites by the one-incidence rule. For a physical set of at least two sites in the union, if it splits at least two pieces, each split costs at least two edges by 2-connectivity. If no piece is split, apply condition 2. For exactly one split piece x, if no other complete piece is included, apply condition 1. Otherwise write T for the full pieces included. The edges out of T missing x number at least two, since they are counted twice in
\[
                   d_Q(T)+d_Q(T\cup\{x\})-4 .
\]
The cut within x supplies two more. These facts give the cut inequality on all such physical sets. In particular the merged union is 2-connected. Its two-passage theorem applies at any designated split of its four contacts.

## Bounding a block, with charges for sites of low degree

Work first in one connected component of Q with at least two vertices. Allow a bridge and a parallel two-site block in the usual decomposition at cut vertices. For any block D put
\[
                w(D)=\sum_{v\in D}(4-\deg_D(v)).
\]
We prove
\[
    |D|\le C_1(w(D)+1),\qquad
    R=2\cdot3^H,\quad h=H^2+2H+1,\quad P_0=4hRP,\quad
    C_1=4hR\big(M(P_0)+1\big).                                 \tag{2}
\]
Two parallel links are allowed as a logical cycle of length two. The two-site cases are immediate. Otherwise take a longest simple logical cycle C in D, of length L. If \(L\le H\), 2-connectivity puts any two sites on a cycle, so the diameter is at most H and the degree-four ball bound R suffices.

Otherwise C is unbalanced. A bridge of C here means a chord, including a parallel copy of a rim edge, or a component of \(D-V(C)\) together with all its incidences at C. Its distinct rim sites are its feet. Between any two feet of one bridge, any ear through that bridge and the two arcs of C give cycles of opposite signs. Exactly one is balanced. Thus the ear has length less than H, and the short cyclic distance of the feet is less than H. Every site off C lies on an ear by a two-fan to C. In particular \(|D|\le LR\), enough if \(L\le4h\).

For \(L>4h\), each bridge has its feet in a short arc of length less than H. Take one foot as origin and the others on its two sides within distance less than H. The distance of the extremes then has to be less than H along this same arc, since the complement is much longer. No component has only one foot by 2-connectivity.

**Separating sites on C.** Take any interval of h successive rim sites. Keep its rim path and all bridges supported entirely on the interval. Any ear in this subgraph between two rim sites has the sign sum of the intervening rim segment, since the complementary arc is longer than H. The same is true of every path between rim sites by summing the identities for its excursions. Each excursion advances fewer than H rim positions in absolute value, and a rim edge advances one. Hence every path between the first H and the last H sites has length at least \((h-2H+1)/H\).

If there were two vertex-disjoint such paths, trim them at their last initial and first final contacts so that they avoid those two end sets internally. Join their ends by the two intervals inside the end sets. This makes a balanced simple cycle longer than H, impossible. Menger's theorem thus gives a single separating site. It is on the rim between the last site of the first end set and the first of the last end set, inclusive, by the direct rim path. No bridge straddles it within its short supporting arc. Such a bridge would be fully inside the chosen interval, since the separating site is at least \(H-1\) edges from its ends. It would allow a bypass between the end sets avoiding that site.

Take \(m=\lfloor L/h\rfloor\) successive disjoint h-site intervals, leaving fewer than h unused sites. Pick their separating sites in cyclic order. Successive ones are more than H edges apart and at most \(3h\) apart. Each bridge lies between successive separating sites, endpoints allowed. Group the rim sites into the corresponding half-open intervals, excluding the first and including the last. Include in each group every off-rim component supported on its closed interval. Each group has at most \(4hR\) sites by the ear distance bound, and hence physical order at most \(P_0\).

**Two seams at a clean group.** Call a group dirty if some site in it has degree less than four in D. There are at most \(w(D)\) dirty groups. Suppose a group and its predecessor are both clean. Both separating sites x,y of this group have all four incidences in D. All interior sites, including the assigned components, have their edges inside the closed group. There is no edge xy by the separation distances, and the open group is nonempty. If a,b count edges from x,y to the open group, apply the four-edge lower bound to the open group with neither, either, or both separating sites included. All these sets are proper. The four quantities
\[
                 a+b,\quad 4-a+b,\quad a+4-b,\quad8-a-b
\]
are at least four. Thus \(a=b=2\). The half-open group is a merged four-pole. Successive such groups have the required two-edge seams.

A run of clean groups therefore supplies the chain from its second member on. If every group is clean one may use the whole cyclic sequence as a chain, ignoring the last-to-first seam. By the chain result \(m\le(M(P_0)+1)(w(D)+1)\). This proves (2).

## Paying for the blocks

Let b be the number of blocks of the component and let \(z'\) be the sum of \(4-\deg_Q v\) there. The case of one block follows from (2). With several blocks, form the tree whose nodes are blocks and articulation sites, joined by containment. Each leaf block has an exclusive site of degree below four in Q. Otherwise its exclusive sites would have at most three leaving incidences, all to its one articulation site, contradicting condition 2. Thus the tree has at most \(z'\) leaves. There are fewer than \(z'\) branching nodes.

Mark all tree nodes of degree different from two. Also mark each articulation site of degree below four in Q and each block containing any site of degree below four in Q. There are at most \(7z'\) marked nodes because a site belongs to at most four blocks. The unmarked nodes form paths alternating between blocks and articulation sites. On such a path every unmarked block has just two articulations and \(w(D)\le6\), since its other sites have all four incidences within the block. Its physical order is at most \(P_1=7PC_1\).

In any such block write x,y for the two articulations and a,b for their degrees in the block. When other sites are present apply the same four cut bounds to the sites of the block with x and y optionally included. The fully closed cut is \(8-a-b\), while the open cut is \(a+b-2e(x,y)\). The inequalities force no edge xy and then \(a=b=2\) by the two half-open cuts. When the block consists of just x,y, the closed cut shows that there are at most two parallel edges. At an unmarked articulation between two unmarked blocks both incident blocks therefore supply exactly two edges, since the total degree is four.

Consequently each unmarked block path gives a chain by using its blocks other than the first and last, taking each block without its preceding articulation and with its following one. Each such group is a proper set with four leaving edges, so the merging assertion applies. It may consist of a single original piece. At each interface the two edges crossing it are precisely the two after the shared articulation. The chain lemma leaves at most \(M(P_1)+1\) unmarked blocks on one path. Contracting unmarked paths in the tree shows there are at most as many of them as marked nodes. Thus
\[
                        b\le 7z'\big(M(P_1)+2\big).
\]
Summing over the blocks gives \(\sum_D w(D)=z'+4(b-1)\), since each articulation of tree degree j was counted \(j-1\) extra times. Equation (2) bounds the logical component order by \(C_1(z'+5b)\).

If Q has more than one component, apply this component argument separately. In a connected physical host each component other than the entire host has a positive exterior count. More generally, for (1) we require that **at most one component of Q have no exterior incidence**, as is automatic in a connected host. An isolated logical vertex has four exterior incidences and satisfies the bound directly. A component with one block uses (2) with \(w(D)=z'\). Multiplying by P and summing proves (1), for instance with
\[
                       C(P)=2PC_1\big(2+35(M(P_1)+2)\big).
\]
For disconnected hosts one may replace 1 in (1) by the number of components of Q without an exterior incidence.

## Application to a truncated-degree core

In a connected cubic host a minimum-cardinality qualifying W satisfies \(b(W)=|\delta(W)|\le |W|/(100\log_2(2|W|))\). For eligible four-shores of orders at most 5354 inside W, suppose as in Pass 250 that there is no full cubic cyclic one-shore. Each such four-shore avoids the union of full cyclic two- and three-shores. Any connected subset of a proper subfamily with just two leaving edges that is a union of the indicated pieces would itself be a full cyclic two-shore in W. Each component of a subfamily has even outward cut and that cut is positive for a proper subset of a component of Q. This gives condition 2. The same lower-shore exclusions give condition 1 inside each piece.

For any disjoint packing of such pieces put \(a=|W\setminus U|\). Then \(z\le3a+b(W)\) and the explicit finite restriction is
\[
               |W|-a\le C(5354)\big(1+3a+b(W)\big).
\]
In particular these bounded four-shores cannot cover all but a vanishing fraction along a growing sequence of qualifying cores. The conclusion here uses a direct cut comparison and honest passages in both the single-visit and double-visit settings. In a host of unbounded degree the finite estimate (1) still charges actual incidences under its hypotheses, but \(3a\) need not bound them.

The finite estimates do not assert any such packing in an arbitrary small core. They do not rule out a single minimal core of bounded order, or a core dominated by three-edge shores. No unrestricted proof or Lean certification is claimed.

## Reproduction and an example requiring both visits

The [assembly checker](check_bounded_four_assembly.py) uses explicit pieces of orders 8, 6, 6 from the older four-port examples. Each meets the paired theorem's hypotheses. The right single passage prices at the first are \(\{1,5,6\}\), the two-track totals through the middle are \(\{3,4\}\) and the left single prices at the last are \(\{1,4,5\}\). All four seam assignments have a physical 16-cycle, while there is no dyadic cycle on a single piece or either adjacent pair. Consequently a single visit per piece would miss every successful cycle here. The small pieces contain triangles and are controls for the chain implication only.

Use Python 3.10 or later with assertions enabled.

~~~sh
python -B check_four_shore_margin.py
python -B check_paired_shore.py
python -B check_bounded_four_assembly.py
~~~

[Margin receipt](check_four_shore_margin.txt) | [paired receipt](check_paired_shore.txt) | [assembly receipt](check_bounded_four_assembly.txt). The assembly arithmetic examples use deterministic sample menus and bit sets of their actual sums. They illustrate the proof and do not replace its universal residue or block arguments.
