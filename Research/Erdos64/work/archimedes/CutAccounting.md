# Real two-edge and three-edge cuts, and obligations at all arities

All results through §4 are finite graph arguments. The host G is connected and bridgeless. Write \(K\) for an upper bound on its genuine series classes. At a true minimum this parameter is assumed absolute only under BC-STRONG. A bond is a cut with two connected shores.

## 1. How much of a large local class is paid for by exposure?

Let X be any subgraph of G. Mark z sites of X covering every missing incidence. Work separately in the components. A **local class** is a class of equal nonzero binary cycle coordinates in X, with all bridges omitted. Then
\[
              \boxed{\sum_Q (|Q|-2K)_+\ \le\ K z .}              \tag{1}
\]
In particular the largest local class has order at most \(K\max(1,z)\) in a connected X. If X is obtained by omitting one real edge and retaining all vertices, **every** local class has order at most \(2K\). This does not say that the number of such classes is bounded.

Here is a proof including the accounting for repeated labels. Contract in a connected X the equivalence classes of vertices inseparable by deletion of at most two edges, deleting loops arising inside a class. This is an equivalence relation by testing all cuts of size at most two. Each such cut is a union-of-classes cut, so distinct contracted vertices can still be separated by at most two edges. Thus the quotient is a cactus, allowing double edges. Indeed an edge in two different simple circuits would give three edge-disjoint paths between two distinct vertices by taking an excursion off one circuit with distinct feet. Those vertices cannot be separated by two edges. The same argument excludes two circuits with two common vertices. The projection of the cycle space onto uncontracted edges is the whole cycle space of the quotient **when the contracted vertex sets are connected**. In this construction the equivalence classes need not be connected, so the following direct verification is important.

Every simple cycle of X projects to an even edge set, hence uses all or none of each cactus circuit. A projected bridge is a bridge in X. Conversely a bridge in X gives a one-edge cut surviving in the quotient. Two edges from different cactus circuits cannot be in one local class. Otherwise deleting them in X disconnects, and the resulting size-two cut survives in the quotient, impossible by the separate circuits. Likewise a member of a nonzero class of size at least two is never contracted because it belongs to a two-edge cut. Singleton classes omitted by the contraction already satisfy (1).

For a cactus circuit Q consider the positions carrying a mark after deleting its edges, including marks anywhere in a branch at a position. The deletion gives exactly one quotient component per position, since separate circuits meet in at most one vertex. Regard the inverse images of those components as groups, without assuming internal connectivity. Let a be the number of marked positions. In a gap between consecutive marked positions, all edges from the first marked position to the next, including both end edges, are in one **ambient** class. Any two cut off their intervening nonempty group union with no lost incidences. There is a nonempty exterior, and G is bridgeless. This also proves the assertion with zero or one marked position by taking the arc missing the mark between any pair. Hence \(|Q|\le K\max(1,a)\).

In the tree with a center for each cactus circuit joined to its positions and ordinary edges for bridges, span just the mark locations. A center with \(a\ge2\) has degree a there. Thus \(\sum (a-2)_+\le z\) by the tree leaf identity, including a component with at most one mark separately. This proves (1). Only a single occurrence per original marked site was required in this tree.

## 2. A rank count for genuine three-edge cuts

Write \(f_e\) for the binary functional recording whether edge e occurs in an even edge set of G. Two different edges have equal functionals exactly when they form a two-edge cut. Indeed deleting one leaves the other a bridge exactly in this case. A three-edge cut is a bond, since every nonempty proper vertex set has at least two exiting edges. Its three coordinates are distinct, with sum zero. Conversely any three distinct coordinates with zero sum give a three-edge cut for **every** representative choice. This uses the elementary cut-space criterion. Given an edge set with even intersection with every cycle, label a vertex by the parity encountered along a tree path from a fixed root. The fundamental cycles show that the given edges are exactly the edges between opposite labels.

**Counting lemma.** A rank-r span of coordinates contains at most \(3r\) distinct coordinates and at most \(4r\) unordered triples of distinct coordinates summing to zero.

Keep one representative edge of each coordinate in the span. Contract all other edges, now using connected components, keeping the representative edges including loops. The cycle space projects onto the full cycle space of this multigraph. In fact the odd remaining sites inside each contracted connected component can be paired by tree paths with symmetric difference. If there are m representatives and v contracted vertices, \(r=m-v+1\) for a span generated by graph coordinates, and otherwise \(m-v+1\le r\). The quotient has no one- or two-edge cut. If \(v\ge2\), then \(3v\le2m\), so \(v\le2(r-1)\) and \(m\le3r\). The one-vertex case gives \(m\le r\).

The three-edge cuts in this quotient are laminar upon orienting away from one root. For two crossing minimum cuts with four nonempty regions, the cut of the intersection and that of the union each cost at least three. Submodularity forces equality and no edges between opposite differences. Applying the same calculation with one complement shows there are no other opposite edges. Denote the edge counts around the four-region cycle by \(a,b,c,d\). The four vertex-region cuts each cost three, so \(a=c,\ b=d\). But one of the original cuts costs \(a+c=3\), impossible. A laminar family on \(v-1\) sites has at most \(2(v-1)-1\) nonempty members by adjoining all singletons and counting branching nodes. This proves the lemma also when no three-cut exists.

**Theorem 1.** For any set T of real edges,
\[
               \#\{B:\ |B|=3,\ B\text{ a cut},\
                      |B\cap T|\ge2\}\le 4K^2 |T|.               \tag{2}
\]
Pad each coordinate class to K options using dummy positions. Pick one option independently and uniformly in each class. Let M be the set of coordinates whose selected option is a real edge of T. Any three-cut all of whose edges are selected and at least two of whose edges belong to T gives a distinct triple in the span of M. The third coordinate is the sum of the other two. Thus at most \(4|M|\) of the counted cuts survive the selection. Each original three-cut survives with probability \(K^{-3}\), since its coordinates are different. But \(\mathbb E|M|=|T|/K\). This proves (2), with no assumption that T is itself an even edge set.

For a collection of cycles of total length D one gets \(4K^2D\) met cuts by summation, with no hypothesis on how often a single edge occurs among the cuts. The number of two-edge cuts meeting one cycle is at most \((K-1)|C|/2\). Thus controlling real series-class lengths has an immediate consequence at the next arity.

## 3. Paying for all three-cut turns, with no congestion assumption

Fix any simple-cycle basis \({\cal C}\). For a bond B and two of its edges, the cost of that pair means the least length of a real simple cycle meeting B in just those two edges. It is finite, by joining the feet on each connected shore. Let \(\Lambda_B\) be the maximum of these costs.

On a three-cut the projections of the basis span the entire two-dimensional even space on the three edges. To see surjectivity just use the three cycles from the preceding paragraph. Pick any two distinct nonzero patterns on the cut from basis cycles \(C_1,C_2\). They directly give two pairs, and the symmetric difference decomposes into simple cycles, one of which uses the other pair. Every constituent meets the cut evenly. It follows that \(\Lambda_B\le|C_1|+|C_2|\). At least one assigned cycle costs \(\Lambda_B/2\) or more. For a two-edge cut any basis cycle meeting it suffices. Consequently for \(s\ge0\),
\[
 \boxed{\sum_{B:\,2\le |B|\le3}\Lambda_B^s
       \ \le\ (4\cdot 2^s K^2+K)\sum_{C\in{\cal C}}|C|^{s+1}.}   \tag{3}
\]
Bonds are counted once as edge sets. No distinction between nested, crossing or disjoint cuts is needed. In particular an edge may participate in arbitrarily many three-edge cuts. This removes the edge multiplicity factor of M/bond_profiles.md in this range. Without an absolute K keep its value in (3).

There is a sharp structural interpretation after deleting a fixed edge e. In a bridgeless graph, a three-cut containing e is exactly e plus two edges of one **nonzero** class in \(G-e\) having different ambient coordinates. Indeed this pair is a cut in \(G-e\), so its sum is zero on cycles avoiding e, hence either zero or \(f_e\) on the whole cycle space. The former is excluded by the different-coordinate test. Any edge of a three-cut cannot be a bridge after deleting e because the two corresponding coordinates are different. Each local class is the union of at most two ambient classes, since equal restrictions differ by zero or \(f_e\). If both occur with sizes a,b the group contributes exactly \(ab\le K^2\) three-cuts. Thus the obstruction can be **many different local classes**, even when every one is short. For example a cubic ladder closed by connecting each end pair through an end vertex, with a further edge e joining these two end vertices, has arbitrarily many cross-sections of this kind. It has no two-edge cut. The rungs give squares, so this is a structural example only.

## 4. All arities

**Closure count.** In a laminar family of nonempty proper shores, the number of different shores whose crossing edges all but at most one belong to the coordinate span of T is at most \(6K|T|+2\). The last coordinate belongs to that span too, by the cut equation. By the counting lemma the set of all physical edges with these coordinates has at most \(3K|T|\) members. After their removal each shore is a union of components, with at most \(1+3K|T|\) such components in total. Apply the laminar count on them. There is no fixed arity in this argument.

For a nested list of distinct bonds separating the same two end sets, suppose there are k edge-disjoint physical paths joining the two sets and every bond has size at most \(k+1\). The union of the paths supplies T, so the bound applies. In fact along one nested list at most \(1+2|T|\) different traces occur at the endpoint vertices of T. At a fixed trace the same crossing edges in T occur. At most one additional edge can be required, and its coordinate is determined by that trace. Thus at most K bonds occur at a given trace. This proof does not treat edge-disjoint paths as vertex-disjoint. With vertex-disjoint paths one may additionally apply the weak path estimate in G or its local version in [BridgeTheorems](BridgeTheorems.md). Across several such lists it suffices to have one global packing. For the three-edge case two paths suffice.

**A common list of short reconnections at every arity.** There is a second accounting that needs no K. For every oriented member U of a laminar family of bonds, put a token on each crossing edge. Use each basis cycle C and each maximal nonempty proper consecutive run of \(V(C)\cap U\) around C. Keep the run together with its two actual crossing edges as one record between their tokens, of cost d counting both crossing edges. A run of all C contributes nothing. If the two exterior ends coincide the record is one physical cycle, otherwise an actual path. For each U these records connect its whole token set. Otherwise on the coordinates of a component of the token graph every basis vector has even parity, since its crossing edges pair within that component. A cycle joining an edge in that component to one outside exists by the bond property, contradicting spanning.

For a fixed C the different run sets are laminar. A run in a smaller shore lies in one run of a larger shore whenever they intersect, and disjoint shores have disjoint runs. There are fewer than \(2|C|\) different nonempty runs, each with the same two crossing edges whenever reused. Hence a single list of genuine records suffices on the chosen sides, with
\[
                \boxed{\sum_{\text{distinct records}} d^s
                      \le 2\sum_{C\in{\cal C}} |C|^{s+1}.}       \tag{4}
\]
Keep the cycle identity if the same path is found on different basis cycles. This charges a reused record only once. It does not grant simultaneous disjoint usage of those paths.

For the reverse sides in a chain the same proof applies. For a branching laminar family of shores, their complements can overlap. One still has \(O(|C|\log(2|C|))\) different reverse records on each C. Indeed a complementary run lies between circularly consecutive positions of \(U\cap V(C)\). Make a tree of its different nonempty traces, adding the full set and singletons. Construct the ordered positions of a parent by starting with its largest child, then inserting each position of the remaining children. An insertion creates at most two ordered neighbor pairs, including at the first nontrivial insertion. A position inserted from a smaller child is charged at most \(\log_2|C|\) times since its new parent has at least twice that child's size. A singleton's reverse record costs one further pair. This gives the asserted bound. For unrestricted families, all possible circular intervals count at most \(|C|^2\) instead.

**Separating out the expensive part.** Let \(T_L\) be the union of the edges of basis cycles longer than L. At a bond of size k the short basis rows restricted to the crossing edges have rank at least \(\min(k-1,k-|B\cap T_L|)\). Indeed any proper subset of the k coordinates is independent by minimality of the cut, and on the columns outside \(T_L\) the long rows vanish. If \(k\ge3\) and this short rank is below two, the bond has at most one edge outside \(T_L\). Thus there are at most \(6K|T_L|+2\) such shores in a laminar family, uniformly over k. At rank two we obtain two independent crossing patterns. For three-cuts they generate all turns. At higher arity these patterns may leave many pairs unconnected, a specific residual obstruction.

When many higher-arity cuts have the same trace on the endpoints of \(T_L\), their common expensive crossings are literal persistent edges. In an increasing chain with t such crossings and sizes at most k, the difference of two shores has edge boundary at most \(2(k-t)\), by symmetric difference. If such costly crossings occur at all, t is at least two by parity on the witnessing long cycle. The repeated-trace case therefore reduces to intervals of strictly smaller *moving* interface per end. It is not valid to treat these intervals as new minima with the same BC premise.

## 5. Quantitative reading and outstanding direction

Use the separate guarded path and quotient inputs of M/expander_basis_moment.md. Write \(p=1/(1-\delta)>1,\ q=1+p\). On the minimum-length basis, for fixed \(0\le s<p\), (3) is \(O_{s,K}(n)\) and (4) is \(O_s(n)\), including the reverse records using a slightly larger exponent to pay the logarithm. The number of three-bonds whose worst prescribed turn costs more than L is
\[
                     O_K(n L^{-p}\log^{2q-1}(2L)).
\]
Indeed apply (2) cycle by cycle above \(L/2\) and use the first moment tail. The low-rank exceptions of §4 obey the same bound plus two, with coefficient \(O(K)\). A family of \(\gg n/L^{1+\epsilon}\) such expensive exceptions at a growing scale, for fixed \(0<\epsilon<p-1\), would contradict these estimates. This last comparison is conditional and no exponent is imported from V804.

The estimates price reconnections, not independent length changes on a common cycle. They distinguish a long class, a high multiplicity of classes through one missing edge, and the separate obstruction of cheap moves in two or more independent directions. Only the first is eliminated directly by BC-STRONG.

## 6. Three physical ports, all six matchings and all shorter seams

Here is a separate order-minimality test. It requires no basis estimate. A clean three-edge cut has three distinct endpoint vertices on each side, each of degree at least two internally. Require that no port is the possible original defect. Take two nested shores U and V with clean three-edge cuts, allowing \(U=V\). Keep the induced left piece U and the right piece \(V(H)-V\) as disjoint graphs, retaining all their internal edges. Their order sum is at most N. Every nonport is full apart from the at most one retained defect. The cuts need not be edge-disjoint. A persistent edge across both cuts is treated as a removed seam.

Number the three ports independently on each piece. Let \(A_i\) be the **actual** menu of simple paths between the other two ports on the left, and \(B_j\) the corresponding right menu. Passing through the unused port is allowed. Make three Boolean matrices indexed by the omitted ports, for \(r=0,1,2\),
\[
                M^r_{ij}= {\bf1}\{(A_i+B_j+r)\cap
                                      \{4,8,16,\ldots\}\ne\varnothing\}.
\]
For each of the six permutations \(\pi\), match left port i to right port \(\pi(i)\) with either an identification at price \(a_i=0\) or an edge at \(a_i=1\). When two or three ports are identified require **no pair of identified positions adjacent on both sides**. This condition is automatic for all matchings if either port triple is independent. It is automatic for the original alignment even with adjacencies, by square exclusion.

All permitted choices with \(|U|+|V(H)-V|-\#\{a_i=0\}<N\) satisfy
\[
                   \boxed{\quad
              \bigvee_i M^{a_1+a_2+a_3-a_i}_{i,\pi(i)}=1.\quad} \tag{6}
\]
The join is simple by the adjacency check and its merged sites have degree at least four. It is an admissible smaller one-defect comparison. A forced dyadic cannot be internal to either side. In following that cycle, a change of side uses a matched edge or turns at a merged vertex. The number of changes is positive and even and at most three, so there are exactly two. This yields the indicated pair of genuine paths. With identifications the matrix test is necessary only, since two independent alleged paths through the same unused merged port need not coexist. When all seams are edges the test is exact.

* For \(U\subsetneq V\), every permutation hits \(M^2\). Thus the zeros have no perfect matching. The ones must contain a full row, a full column or a two-by-two rectangle, by Hall on three positions. The same conclusion holds for \(M^0\) when every identification is legal. This goes beyond noticing one mandatory alignment in a reduced graph.
* For **one actual cut**, number by the real alignment. Its diagonal \(M^2\) vanishes. Shortening just seam i in (6) now requires a one in the other two diagonal entries of \(M^1\). Therefore at least two different port pairs give true cycles of length \(D+1\) through the cut, with possibly different powers D. All three identifications also force at least one diagonal \(M^0\), giving an actual \(D'+2\) cycle on restoring the three unit seams. No equality of exponents is claimed.
* More generally fix a permutation on which all zero choices are legal. If its \(M^1\) entries vanish, all three entries on that permutation of **both** \(M^0\) and \(M^2\) must be one. If it has just one \(M^1\) entry at i, that entry is required also in \(M^0\) and \(M^2\). Use the single zero at i and then the single one at i. These shortenings are available even for a single original cut. For at least two \(M^1\) entries the mixed binary choices already pass the numerical test. One must still test all zero and, at strict order, all one.

This test does not need a common price scale for the turns, in contrast to the positive-excess coverage theorem M/three_port_cover.md. It also does not give independent lengths at different cuts. At four interfaces a simple cycle can use four crossings. Testing only a pair of price matrices there would be invalid, as the simultaneous-passage issue in V826 illustrates. The rank and common-record comparisons of §4 continue to apply.

There is a small exact refinement. In addition to the unrestricted menu record the lengths realizable **avoiding** the unused port on that side. If the unused pair i is identified, require one of the two paths to come from such an avoiding list. If it is joined by an edge, use both original lists. Now the Boolean condition is exact for every legal matching and seam choice, since the two open paths have no other possible common vertex. The negative check in check_ports.py uses two paths of lengths 3 and 5 through port 2 between ports 0 and 1. The three identifications give a triangle and a pentagon meeting at 2. Adding lengths without this flag predicts 8 incorrectly. This checks the graph logic, with no minimum-degree claim for the fixtures.
