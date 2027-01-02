# A near-linear count of differences below a prescribed price

2 January 2027 UTC. The prescribed price here can be far below the longest available path. We use one ordinary path at that price as a reference. It need not be longest, shortest, locally shortest, or chosen in any other special manner. Its endpoints can have unbounded degree, and arbitrarily many ears can point to the same old path site.

## 1. A finite rail count at one cut

Take a simple path P of length m. At one cut between consecutive P vertices consider N pairs of its sites
\[
                      x_i\le u<y_i,\qquad 0\le x_i<y_i\le m .
\]
For each pair take a private open ear of fixed price p. It is simple, internally off P, has just these two P ends, and has no interior intersection with another ear. Allow chords different from P edges. The \(x_i\)'s are distinct. Require \(p\ne y_i-x_i\) for every i. No forbidden cycle hypothesis is needed. Let B be the set of terminal price increments from using either zero, one or two selected ears and otherwise P, always on a simple path with the same ends. Put \(q=|B-B|-1\). We claim
\[
                          N\ll q\ln^2(2m).                       \tag{1}
\]

Each individual increment \(p+x_i-y_i\) is nonzero. When \(x_i<x_j,\ y_i<y_j\), the path taking ear i, going backwards on P from \(y_i\) to \(x_j\) and taking ear j gives one actual increment \(2p+x_i+y_i-x_j-y_j\). Subtract the j-only increment, then subtract the result **from \(2p\)**. The resulting signature
\[
                                p+2x_j-x_i-y_i
\]
thus belongs to \(2p-(B-B)\). It is injective in j at fixed i. We have not used both terminal options on a single path.

At each node of a recursion order the remaining rows by increasing left coordinate. Cut into a first half and a second, giving the first half the floor size. Also order by **decreasing** right coordinate with ties broken by increasing left coordinate, and take the same two sizes. There are r rows of the first left half in the second right half, and exactly r of the second left half in the first right half. At \(r>0\) every row i of the first group and j of the second satisfy the strict crossing inequalities by the tie rule. Count both groups using the r signatures at one fixed i. Drop the two groups. Recurse on the two remaining halves separately. Count a singleton terminal node by its ordinary nonzero increment.

At each depth the left ranges of different nodes are disjoint and correspond in order to **weakly reversed** right ranges, including between nonadjacent nodes. For one node put
\[
 a_0=p+\min x-\max y,\qquad
 a_1=p+\max x-\min y,\qquad w=\max x-\min x.
\]
The intervals \([a_0,a_1]\) are disjoint at the depth by the strict ordering on the left. Singletons together cost at most q. For nodes with \(2^j\le w<2^{j+1}\), all their signatures lie in \([a_0,a_1+2^{j+1}]\). These enlarged intervals have bounded multiplicity since the originals are disjoint and each has length at least \(2^j\). Explicitly, those containing a given value either contain it originally or have their right end within \(2^{j+1}\) to its left, with successive right ends more than \(2^j\) apart. Hence \(O(q+1)=O(q)\) rows are charged in this width class at this depth, since \(q\ge1\) for a nonempty test. The two logarithms in (1) count the classes and depths.

## 2. Private witnesses on a whole path

Let \(1\le t\le m\) be an integer. Each witness now has price at most t and different from its own span. Its **designated tip** can be either end, with all designated tips distinct. Assume again that the open parts are private. Let A consist of lengths of actual simple paths with the ends of P through cost \(10m\), and put \(q=|A-A|-1\). The number of witnesses is
\[
                               O(t q\ln^3(2m)).                  \tag{2}
\]

Cut P recursively by balanced halves in number of sites. At a cell of more than \(2t\) sites consider the records first separated there. For each price and each orientation of the designated end, apply (1) or its reflection on the cell. Use as the local list all terminal prices there through two witnesses, plus the unchanged portion. At any fixed depth the cells are disjoint and their witnesses are different. A single choice per cell can be made simultaneously, adding at most \(2t\) extra steps per active cell. Thus the total prices fit within \(10m\). Their difference sets add independently and the sum of their local cardinalities minus one per cell is at most q by integer sumset addition. This proves the charge (2) for all separated witnesses. In each final cell of at most \(2t\) sites pay at most \(2t\) witnesses using distinct designated tips. Every nonempty such cell supplies at least one nonzero increment. The final cells are disjoint and each has at least t sites unless the initial path already qualifies, so this activation also fits the cap. This proves (2).

## 3. Intersections of witnesses

Take all P positions with **some** nonexact short ear, meaning that price is at most t and differs from its span. Write W for their number. With the same A and q,
\[
             \boxed{W\ll
                 t q\exp(O(\sqrt{\ln(2m)\ln\ln(8m)})).}           \tag{3}
\]
If \(q=0\), each individual ear already gives a contradiction. We can suppose \(q\ge1\). Chords cost \(O(tq\ln^3(2m))\) by §2, assigning one per start and losing at most two in making the chord edges different. Take one nontrivial witness at every other start, retaining its first ordinary neighbor off P.

Cluster the witnesses using the graph off P and [the growing-ball choice](expander_growing_cycle.md#4-few-nonlocal-contacts). Count first neighbors with multiplicity. Center a ball at one of the remaining first neighbors. For some \(1\le j\le 4\lceil\log_2(2m)\rceil\), its radius-\((j+1)t\) count is at most twice its radius-\((j-1)t\) count, since there are at most \(m+1\) choices in all. Retain the inner witnesses, all of whose open parts lie in the radius-jt ball. Discard all other witnesses meeting that ball in their open parts. All discarded first neighbors are in the outer ball, so at least half survive among those removed at this selection. Delete the middle ball from the working graph and repeat. Each subsequently unprocessed witness still has its open portion in the remaining graph. This keeps at least half the starts, assigned to disjoint balls in the successive graphs.

One witness per ball has private interior, so the number of used balls is \(a\ll t q\ln^3(2m)\) by (2). In each take a shortest-path tree to the selected first neighbors, adjoin the one original incidence to each designated start as a leaf, and prune. The resulting trees are disjoint, meet P only in their own distinct designated starts and have leaf distances \(O(t\ln(2m))\). A singleton leaf in a tree is allowed. If \(q t\ln(2m)\) exceeds a sufficiently small fixed multiple of m, then (3) is automatic. Otherwise every use of at most \(2(q+1)\) tree turns in [the difference-forest test](price_difference_forest.md#1-statement) costs at most \(10m\) including the original rail, so its budget parameter is at most q.

Here is a uniform version of the elementary forest count needed for (3). If U is the number of leaves, for every \(0<\rho\le1/2\),
\[
               U^{1-\rho}\le
                       \exp(C\ln(2/\rho)/\rho)(q+a) .           \tag{4}
\]
To see this apply [the same induction](price_difference_forest.md#4-induction-on-all-leaves) to the forest's own budget, denoted by q in this paragraph. Suppose a minimum U fails (4) at some \(\rho\). At its median leaf cut the straddling blocks have size at most \(2M\) with \(M\le C_0(q+1)\ln(2+U)\) by [the fixed-cut calculation](price_difference_forest.md#3-straddling-a-fixed-cut), at an absolute \(C_0\). Thus
\[
                 2M/U\ll e^{-C\ln(2/\rho)/\rho}/\rho
\]
since \(U^{-\rho}\ln(2+U)\ll1/\rho\). Take C sufficiently large that \((2M/U)^\rho<\rho/100\), uniformly. In particular all sublists are smaller. The shifted-block induction there gives at most \(2U(2M/U)^\rho<\rho U/50\) straddling leaves on either side. After dropping their trees entirely, each remaining side has at least \(U(1/2-\rho/25)\) leaves. The rounding uses \(U\ge\exp(C\ln(2/\rho)/\rho)\) on a violation. The sum of the \(1-\rho\) powers of these two counts is greater than \(U^{1-\rho}\), since \(2^\rho(1-2\rho/25)^{1-\rho}>1\). The budgets and tree counts of the two sides add, contradiction. This proves (4).

Use \(\rho=\min(1/2,\sqrt{\ln\ln(8m)/\ln(2m)})\). Since \(U\le m+1\), (4) and the bound on a prove (3). The factors polynomial in \(\ln(2m)\) are absorbed by the exponential.

## 4. Applying one protected scale to an arbitrary path

Assume the one-scale price hypothesis of [the jump proof](radial_jump_gap.md#1-statement) at r, with its fixed \(\mu,\epsilon\) and rounding conditions. Use any simple P of length \(m\ge100r\) in X. Let A be all true lengths between its ends through \(10m\). Then
\[
           \boxed{\displaystyle |A-A|
                \gtrsim \frac m{r^2}
                       \exp(-C\sqrt{\ln(2m)\ln\ln(8m)}).}        \tag{5}
\]
More precisely for \(m\ge1000r\), either this bound on \(|A-A|-1\) follows from the count (3), or A itself contains an interval of width at least \(m/4\).

Use (3) at \(t=5r\). Take all consecutive complete r-windows on P with every site at coordinate distance greater than t from both ends and all starts counted in W. If \(W>m/(100t)\), apply (3) directly. Otherwise the total length of kept windows is at least \(m/2\), since each start or end rules out at most \(2t+2r+2\) edges. Every X path of length at most t from a retained site pays its coordinate displacement at every P visit. Before the first violation, all prior contacts are within t coordinates of that site. A shortening ear from such a contact would be counted in W. This is the same first-contact test as for the [jump cycles](radial_jump_gap.md#4-one-physical-jump-cycle-reaches-the-chosen-power), with no assumption about longer P shortcuts.

Each retained window is therefore geodesic and permits the interval of increments \([\lceil\epsilon r\rceil,\lfloor(1+\mu)r\rfloor]\) independently of every other window. Inspect the two prescribed poles of each replacement. An intersection with another window's choices would join two extreme poles of separation at least \(2r\) in strictly fewer steps. An internal P visit outside its own window is also impossible by the two strict distance inequalities. Thus all increments add on **one simple path** whose price stays below \(10m\). This gives the ordinary interval claimed, proving (5) after increasing the coefficient in its bounded range.

There is a useful protection for an open region U with exactly two true exterior neighbors s,t in X. If P is a proper path from s to t in U, let A count **only proper s,t paths in U** at the same cap. Then (5) still holds. In (3) count only starts strictly internal to P. Every corresponding ear with interior off P stays in U up to its final endpoint, since it cannot pass through s or t. The clustering trees operate in \(X-V(P)\) attached from U. Hence they too and both kinds of reversal use real proper passages, allowing s or t as final tips. When using the protected windows, their witnesses up to the first possible label visit satisfy the same displacement check, excluding such a visit from farther than t. All resulting choices use only U internally. This extension does not require U itself to be 2-connected.

## 5. Ordinary counts, extremes and unit changes

Always \(|A|\ge\sqrt{|A-A|}\). In fact the actual prices also have linear width at \(m\ge1000r\). If their minimum is less than \(m/2\), use that minimum and m. Otherwise, for the unrestricted X pair, its geodesic of length at least \(m/2\) can be tiled in full r-steps exactly as in §4. This yields the linear width through the same cap. For a proper pair use instead the middle half of a shortest proper route. Its sites have clearance at least one quarter its price up to rounding, since any shorter approach to either of the two contacts would shorten that route. A competing exterior path is not a proper path. All r-window tests there stay inside U, are X geodesic and extend independently with both flanks fixed, proving linear width also in this case.

Here is a separate way to guarantee a unit step below the cap even when §4 by itself gave only a cardinality. Use the full [restart hypotheses](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) and work in X of order \(n\le2N\) with z original lows. Fix \(c>0\), \(t_0=C(1+z+n^c)\), or \(t_0=C(1+z+\Psi(n))\) on the [quantitative inputs](restart_rate.md). At \(m\ge C't_0\), with C and \(C'\) large enough, A contains a unit pair. The claim includes the proper two-contact case.

Start at P. Grow an edge set within the permitted graph by all ambient simple cycles of length at most \(D=\lfloor m/(C_2\ln(2n))\rfloor\) sharing an edge with it, for \(O(\ln(2n))\) rounds. The permitted graph in the proper case has just U, its true two contacts and all edges incident with U. In the unrestricted case it is all of X. Adjoin only the permitted edges of each cycle. In the proper case any such cycle not wholly permitted either has no permitted edge or uses one proper passage between the contacts, by simplicity. Hence the adjoining operation keeps the set connected. Use \(C_2\) sufficiently large that the sum of the round bounds is below \(m/2\). By the [rank upper bound](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) at a sufficiently large fixed exponent we have \(\tau_D\le O(1+z)\), since \(D\gg n^{c/2}\) here. In the quantitative form use [the global bound](restart_rate.md#6-the-single-test-scale), taking the coefficient in \(\Psi(n)\) large enough to leave room for the logarithm in D. Again \(\tau_D\le O(1+z)\).

Throughout, any edge in the wave lies on a simple path of cost at most \(m\) plus the sum of the generator budgets so far, with the prescribed two ends. Indeed add a formal edge between the ends of P and apply [the marker move](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices). A digon with a genuine terminal edge is permitted here, since the marker is removed. If a generator also uses exterior edges, all its permitted edges in the proper test lie on the single short proper passage just described, which may itself be used as the new path. The marker is never a physical edge.

At every stage mark the original lows, the two ends of P and every site missing an X incidence. If these are below a sufficiently small fixed fraction, apply [the local alternative](expander_local_alternative.md#1-the-local-alternative) at a fixed number of unit choices, say eight. On a small adjustable cycle, take one of its edges as the designated wave edge, and replace the complementary portion away from the marker by the better of the two adjustable arcs, as in [the two-arc proof](expander_edge_tail.md#2-retaining-a-specified-edge). At most two choices are lost at the contacts. The retained choices have true nonport stars, so the other part of the path cannot enter their supports except by a port. At a small open two-contact set avoiding the marks, use the designated path through one of its incident edges. Since neither endpoint is in the open set, this transit can be changed between its two contacts. In either case removing the marker gives two unit-separated prices below \(2m\) at large m. In the proper case neither path uses any site outside U or its contacts, or the direct edge between the contacts.

If the unit pair cannot be obtained, a fixed fraction of all visited vertices therefore have missing incidences, apart from the old \(O(z+1)\) bill. This bill is negligible compared with the size of the starting path on increasing \(C'\). The [selected incidence rank](geodesic_rise.md#3-testing-a-subset-of-the-incidence-rows) gives rank at least half this missing-site count minus a constant even after excluding the two endpoints. Each nonzero coordinate of a short generator there requires a new **permitted** edge, even in the proper case since every X incidence at an ordinary site belongs to that permitted graph. Thus the number of new edges is at least half the difference of this rank and \(\tau_D\), a fixed positive proportion of the current edge count by hereditary sparsity. Here choose \(C'\) large enough to absorb the fixed rank coefficient. Taking sufficiently many fixed multiples of \(\ln(2n)\) growth rounds and then choosing \(C_2\) for that many rounds gives more than the total ambient order of edges, impossible. The thresholds in the rank test still hold since \(C_2\) is fixed.

## 6. Consequences and limitations

At \(z=O(1),\ m\ge n^b\) for any fixed \(b>0\), use the one-scale test at \(r\ll_\epsilon m^{\epsilon/4}\) for any fixed \(0<\epsilon<1\) by choosing a sufficiently small fixed exponent. Then \(|A-A|\ge m^{1-\epsilon}\) eventually. In the [quantitative form](restart_rate.md#1-result-and-input-choice), at \(z=O(1)\) and \(m\ge C'\Psi(n)\), (5) gives \(|A-A|\ge m/\Psi_1(n)\) for a possibly larger coefficient in \(\Psi_1\). Thus an arm to a forbidden vertex with a large maximum cannot have arbitrary sparsity on every smaller price scale. This does **not** require two copies of its own traversal on a single cycle.

For two independent menus with \(|A_i-A_i|\ge m^{1-\epsilon}\), the sum has cardinality at least \(m^{3(1-\epsilon)/4}\) by the [difference injection](price_difference_seed.md#2-from-differences-to-simultaneous-prices). Any fixed number j of independent menus gives exponent \((1-\epsilon)(1-2^{-j})\). A return through a common vertex permits only the two approaches that have been checked for actual disjointness. The calculation does not supply a third visit there or exact coverage at a prescribed price.

[The ordinary price count](radial_local_prices.md) improves (5) with the extra fixed-price paths and tree inputs. The [joint finite controls](radial_local_prices_check.txt) include the actual reversal formula in §1.
