# Pass 227 — Physical extension restrictions on the tight pentagonal prism

**Status: OPEN.** The principal has just archived the pre-Vise [five-edge balanced-cut analysis](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/five_profiles.md), [hexagon count](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/hexagon_budget.md), and [hyperplane four-loss prefix](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/four_projection.md). The last leaves the large branch 48<=u<=57 pending for four-loss projections of order 26, 28 or 30; the small branch is u<=24. Here we strengthen the physical extension obligations of its tight local prism example in the small branch. This is not a proof that every small-branch witness contains that prism, and not a closure of either branch.

## 1. Setup and short exterior returns

Let G be a least subcubic two-defect graph of order 2u, with exactly two bivalent sites, all other vertices cubic, and no dyadic. Assume it is in the balanced maximum-cut profile from the principal's five-edge result: u vertices in each part, six bivalents in each part in the crossing graph B, and two original bivalents in the same part. Monochromatic edges form a matching and do not touch the original bivalents. Use the verified lower bound M_3>=36, so the small branch is 18<=u<=24. The ordinary order comparisons below are at M_3 (not the unrestricted M).

Suppose B contains the principal's 20-site prism P. Using its [padded triples](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/check_prism_control.py), the columns 0,...,9 have triples

    (0,1,2) (1,3,4) (3,5,10) (4,5,6) (6,7,8)
    (2,7,9) (8,9,11) (0,9,12) (0,3,13) (5,8,14).

Keep only rows 0,...,9, numbered 10,...,19 as physical row vertices. This is the once-subdivided two pentagonal rails with their five joining edges unsubdivided. Its sockets (bivalent in the prism) are {2,6,7,8,9} and {11,12,14,16,17}. All remaining prism vertices are cubic. Extra crossing edges within P between its sockets are impossible by the old-path test: every exterior return between distinct sockets of length at most six with the parity prescribed by the P colors creates a physical power cycle. This was previously checked by the principal; our literal path enumeration rechecks all 135 instances. We will also use the same test for any path in G off P with the indicated parity, regardless of what types of edge it uses.

Call a path between distinct sockets, internally outside P, a parity-reversing return if its length parity is opposite to the parity of the two sockets' P colors. A monochromatic chord inside P is an exterior return of length one of this type. A path of length two through a shared outside neighbor of opposite-color sockets is another such return. These terms only describe the two endpoint colors and actual length; no assumption about the color of its internal vertices is needed.

## 2. Two short parity-reversing returns cannot coexist arbitrarily

We independently enumerated the simple paths inside P between all ten sockets. For two parity-reversing exterior returns with **four distinct endpoints and disjoint outside interiors**, a sufficient exact closure test is a pair of disjoint paths inside P joining the endpoints crosswise, with total path length plus the two exterior lengths a,b a power of two. The four paths then form one actual simple dyadic. Test both cross-pairings, enumerating full vertex masks. The following table is the number of endpoint patterns for which this test succeeds, out of the number tested (unordered pairs at equal lengths):

| a | b | closed / total |
|---:|---:|---:|
| 1 | 1 | 130/130 |
| 1 | 2 | 300/300 |
| 1 | 3 | 260/260 |
| 1 | 4 | 300/300 |
| 1 | 5 | 260/260 |
| 1 | 6 | 300/300 |
| 2 | 2 | 200/200 |
| 2 | 3 | 300/300 |
| 2 | 4 | 400/400 |
| 2 | 5 | 300/300 |
| 2 | 6 | 380/400 |

In the last line, fix the endpoint pair of the length-two return. The length-six endpoint pairs surviving the closure test form a matching, of size at most **two**, on the other sockets. This additional property was checked literally for each of the 25 opposite-color choices of the length-two return; the full 20 exceptional pairs are in the receipt. These are exact physical tests, not estimates based merely on the sets of possible connector lengths.

## 3. No internal monochromatic chord when u<=24

There can be at most one monochromatic edge inside P by the first line of the table. Suppose there is one. Let tau count the original bivalent vertices of G in P (0<=tau<=2); such vertices must be among its sockets and do not touch the monochromatic edge. Every one of the remaining a=8-tau sockets has a single edge to a vertex outside P. All such outside neighbors are distinct: a coincident pair would give a parity-correct length-two return or a parity-reversing return disjoint from the existing chord, forbidden by section 2. More generally between these a active sockets **no exterior return of length at most six exists**, whether parity-correct or parity-reversing (the chord uses two entirely different sockets).

Count the first three exterior layers from those a sockets in the full graph G. There are a distinct first neighbors. Write T=2-tau for the maximum number of exterior original bivalent vertices; let T_1,T_2 count them in the first two layers. Each first neighbor has two available incident edges outward if cubic, one if bivalent. No first-neighbor edge can meet another first neighbor (return length three). Their other neighbors are all distinct across roots (length four) and give at least 2a-T_1 second-layer vertices. For each root the second-layer vertices may be siblings joined by a single edge (a triangle in the exterior is permitted); even then together they have at least two remaining incidences, or at least one if the root is bivalent, less the number of bivalent children. No other edge within the first two layers is possible unless it makes a short return between different sockets. Two siblings cannot share a new neighbor (C4); no collision across roots at the third layer is possible (return length six). This gives at least 2a-T_1-T_2 third-layer sites. All three layers are disjoint, avoid P, and therefore

    |G-P| >= 5a-2T_1-T_2 >= 5(8-tau)-2(2-tau) = 36-3tau >=30.

But 2u-20<=28. Contradiction. Thus **no monochromatic chord inside the prism** is possible in the small range. This argument explicitly permits exterior triangles; using binary-tree expansion without this allowance would be invalid.

## 4. No shared outside neighbor either

There are now a=10-tau active sockets, all attached outside P. If two sockets share a neighbor x, they must have opposite colors by the parity-correct length-two exclusion. At most two can share x, and there cannot be another shared outside neighbor, by the (2,2) test. Thus every other active socket has a unique first neighbor. Let m=a-2=8-tau be their number.

For any of these other sockets, an exterior path of length at most five to x would extend one more edge to one of x's two opposite-color sockets with the correct parity, closing a dyadic. This also shows that the radius-three portions from the m other sockets do not use x; and none of their first three layers can coincide with a site at distance at most three from either of x's sockets along the branch through x (such a meeting would produce a parity-correct return of length at most six, choosing the appropriate one of its two sockets). Formally if paths meet, shorten at their first common site before concatenation, then choose the last edge from x to an appropriate socket. No interior P vertex occurs.

Among the other m sockets, a return of length at most five is impossible: the parity-correct case uses the original P menu, the parity-reversing case is disjoint from the length-two return (as just shown for x) and uses the (2,b) test. Thus their first and second layers have at least m and 2m-T_1 distinct sites, with no cross-root edges up to these layers. As in section 3, allowing sibling edges within a root's second layer, the root supplies at least 2 minus the number of bivalent sites in that root and its children additional incidences to the third layer. Two incidences from the same root cannot share a third vertex (square exclusion). A third vertex shared by two different roots makes a length-six outside return. It must be parity-reversing, and it uses an allowed endpoint pair in the last line of the table. For this fixed shared neighbor x, those pairs are a matching of at most two pairs. Third sites cannot have incidences from three roots because two of their socket colors would agree. For each allowed pair of roots, the number of distinct third-layer sites is at least the maximum of their two counts of outgoing incidences; without a paired root every incidence reaches a distinct site. Hence at least 2m-T_1-T_2-4 third-layer sites altogether. Even if every remaining exterior bivalent lies in these layers, the first, second, third layers from the m ordinary sockets require

    5m-2T-4 = 5(8-tau)-2(2-tau)-4 = 32-3tau

sites. If tau<=1 this is at least 29, greater than 28 already. If tau=2, there are no exterior bivalents, so the distinct shared root x is cubic and has one more neighbor; that neighbor is cubic and has two further distinct neighbors. These four sites on the branch through x cannot be in the ordinary three-layer portions by the parity argument above. We thus need at least 26+4=30 outside vertices. This also contradicts 2u-20<=28.

Consequently **every active prism socket must attach to a distinct exterior vertex** in the small branch, even in the full nonbipartite graph G. This is a global-degree restriction absent from the principal's local prism control.

## 5. Between four and seven of the prism sockets have crossing extensions

Return to B, the balanced bipartite crossing graph. Write p,q for the numbers of prism sockets in the two parts receiving exterior *crossing* edges; x=p+q. All other sockets are bivalent in B. Its exterior B-P has equal parts v=u-10 between 8 and 14 and deficit 1+x **on each side**: 1+p exterior bivalents on the first side plus q lost crossing incidences there, and symmetrically. The two-free-column bound of [Pass 223](Pass-223.md), using projection below M_3 here (all compared column sides have at most 14 sites and the projection is subcubic), requires at least four deficit on each side. Hence x>=3.

If x=3, equality all-trims degree at least two applies, so B-P itself has minimum degree two, exactly four bivalents in each part and otherwise cubic. In the binary padded-triple quotient the dimension is four, all row labels distinct nonzero; thus v+4<=15, v<=11. We exhaust v=8,9,10,11 directly below and no such simple bipartite graph exists even forbidding only C4 and C8. This rules out x=3.

For the upper bound, count the first three exterior layers of B from the p+q crossing sockets. No exterior path of length at most six joins different sockets because B is bipartite, so these layers are separate as in section 3, but B cannot have sibling edges. Let a,b be the numbers of bivalent first neighbors in the first and second part; let c,d be the corresponding numbers of bivalent second-layer vertices. The first part has q first-layer sites, 2p-b second-layer sites and 4q-2a-d third-layer sites, all distinct; the symmetric second-part count is p+2q-a+4p-2b-c. Since a<=min(q,1+p), b+d<=1+q (the entire exterior bivalent budget on the second side), the exterior part sizes satisfy

    v >= 2p+4q-1-2min(q,p+1),
    v >= 2q+4p-1-2min(p,q+1).

For 0<=p,q<=5 and p+q>=8 the maximum right side is at least 15, impossible when v<=14. Thus **4<=p+q<=7**. Since no internal monochromatic chord is possible, all other nonterminal sockets must be matched by monochromatic edges to exterior bivalents. In the part containing the two original terminals, if tau_P of those terminals lie in P, this further implies p+tau_P>=3 (there are 5-p-tau_P sockets needing mono edges, but only p-1+tau_P available exterior endpoints). In the other part q>=2. These inequalities also follow if swapping the roles of the parts. They materially restrict the remaining extension shapes but do not yet exclude all of them.

## 6. Exact finite replay, scope and next step

`PrismExtension227.js` includes the complete small exterior search. For equal parts v=8..11 it inserts v-4 cubic rows followed by four bivalent rows. Columns must end with degree 2 or 3 (which forces exactly four bivalent columns by degree sums). At each step columns with identical earlier row incidence histories are interchangeable: maintain only a canonical selection from each equivalence class, with no row-neighborhood ordering constraint. Every candidate is rejected if it forms C4 or C8: a new row would close an alternating path using one or three distinct earlier rows with distinct column vertices. Degree upper bounds and remaining capacity are also tested. All row orders in the degree classes are allowed. No terminal row assignment survives; the depth-call totals are 412, 733, 1,594 and 8,855, respectively. This is an exact finite elimination of the x=3 profile, not a search over all possible prism extensions. The same source verifies the physical two-return table and length-six exceptions, and the layer upper-bound arithmetic. No Lean verification is asserted.

The next finite prism target is to use the prohibition of shared first neighbors and the restrictions on length-three and higher wrong-parity returns jointly with the matching of monochromatic endpoints, for the remaining crossing attachment count 4--7. The broader small branch requires a proof of prism or other saturated-component supply, or a separate exclusion of its low-excess hexagon configurations. The large branch still has its independent four-loss search gap. No unrestricted resolution, and no claim of seven-high-column closure, follows from this pass.
