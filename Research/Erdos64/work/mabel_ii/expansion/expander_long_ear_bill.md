# Charging long first returns to failures at one fixed distance

2 January 2027 UTC. This is an order-free version of [the ear geometry](ear_restart.md). The base may be disconnected and contain old ears of arbitrary lengths. Starting sites need not be on geodesics. Other endpoint collisions at old vertices are allowed. No rank, path exponent, comparison cutoff or degree bound is used.

## 1. The finite statement

Let X be a finite simple graph with no cycle of power-of-two length. Fix \(0<\mu\le1\), \(0<\epsilon\le\mu/10\) and an integer \(d\ge20/\mu\). Call a d-edge X-geodesic section successful when every integer price in
\[
                       [(1+\epsilon)d,(2+\mu)d]
\]
is realized by a simple path between its ends whose open sites lie strictly inside both X balls of radius d about those ends. Put \(F_d\) equal to d times the maximum number of failed sections with pairwise disjoint closed \(3d\)-neighborhoods of their **whole sections** in X. Any larger bill, for instance one using disjoint two-ball domains, also suffices.

Take a nonempty base subgraph B with c connected components, isolated vertices included. Fix an integer \(t\ge1\). Take records i with different starts \(x_i\in B\). At i use a simple B ear \(E_i\) from \(x_i\) to a different \(y_i\in B\), otherwise off B, **shortest among all such ears from \(x_i\) of length at least t**. Denote its length by \(l_i\), its first neighbor after \(x_i\) by \(w_i\), and its last neighbor before \(y_i\) by \(z_i\). Suppose
\[
            l_i\ge L\ge 10^9(d+t)/\mu,\qquad
       d_{X-V(B)}(w_i,w_j)>10t\quad(i\ne j).
\]
For m records,
\[
 \boxed{\displaystyle m\le12(c-1)+
                    \frac{10^4}{\mu L}\big(|E(B)|+F_d\big).}    \tag{1}
\]
After excluding at most \(10(c-1)\) of them one has
\[
 \boxed{\displaystyle \sum_{\rm others}l_i
       \le \frac{10^4}{\mu}\big(|E(B)|+F_d\big)+ (c-1)L .}       \tag{2}
\]
In particular **all** the lengths are charged on a connected base. There is no comparable-length grouping or log loss in the range of the \(l_i\). Section 6 gives local and stronger spacing conclusions.

The common-base hypothesis is real. An ear chosen relative to a smaller graph may hit the enlarged base before the indicated threshold. Both ear minimality and first-neighbor separation here are tested at the common B.

## 2. A one-sided conflict and two metric inequalities

Orient a conflict from j to \(i\ne j\) if \(y_j=x_i\) or \(d_{X-V(B)}(w_i,z_j)\le t\). There is at most one target of each kind, by the different starts and first-neighbor separation. Every induced subgraph of the undirected conflict graph has at most twice as many edges as vertices. Thus it is 4-degenerate. Use five independent color classes, working within one class at a time.

Use ear coordinates from their starts. Suppose open sites \(E_i(s)\), \(E_j(u)\) of different records in the class are connected off B by a path of length h, allowing a common site at \(h=0\). Then
\[
 \begin{split}
     |(l_i-s)-(l_j-u)|&\le h,\\
              s+u+h&\ge \max(l_i,l_j),\\
              s&\ge l_i/2-h,\qquad u\ge l_j/2-h.                \tag{3}
 \end{split}
\]
Take the prefix on i, the connection, and the suffix on j to \(y_j\). This is a walk whose only B sites are its different ends. Erasing loops preserves both endpoint edges since neither endpoint is revisited. The surviving path has length at least t by the absence of the conflict to i: its two end neighbors are \(w_i,z_j\). It is a qualifying ear from i, so its cost is at least \(l_i\). Reverse the roles for the other inequality. For the second bound take the two prefixes. Now separation of \(w_i,w_j\) gives price at least t after loop erasure and either orientation qualifies. The last bounds follow by combining the first two, for instance \(s+h\ge l_j-u\ge l_i-s-h\).

The first inequality concerns the **remaining length** to the other end, even when those ends coincide. Ordering by the amount already traveled would not give the needed separation at unequal lengths.

## 3. Greedy additions to the same graph

Put
\[
                   R=\lfloor \mu L/10^6\rfloor
                                  \ge 1000(d+t).
\]
Start the working graph \(\Gamma\) with B. We use a multigraph, retaining separate copies of every step added to the base. Its vertices are actual vertices of X. While any records in the color remain, consider two types of contacts.

* A point at coordinate s inside a remaining ear i can reach an open point at coordinate u of another remaining ear j by a path of at most \(10R\) steps off B.
* A point at coordinate s inside a remaining ear i can reach a vertex of \(\Gamma-V(B)\) by a path of at most R steps off B.

In the first type consider both orientations. Allow zero steps throughout. Maximize \(l_i-s\) among all contacts of both types.

For a contact of the first type add the prefix from \(x_i\) to s, the indicated path, and the reverse prefix from u to \(x_j\), as one walk between old sites. Remove both records. For the second type add the prefix to s and the path to the old graph, removing i. If no contact exists, add any remaining ear in full between its two B ends and remove it. The old graph is updated after every addition.

Every vertex of the working graph outside B is within distance \(5R\) off B of an open point of a removed ear. This holds for the inserted prefixes themselves and for the first type of connector by its length. For the second type it holds by proximity to its own new prefix, without any accumulation of distances to older records. Therefore in the second type the chosen point is within \(6R\) off B of an open site of a **different** original ear in this color. By (3) in both cases, the length \(p_i\) of each used prefix satisfies
\[
                              p_i\ge l_i/2-10R\ge l_i/3.         \tag{4}
\]
This includes \(p_i=l_i\) in the last case.

If two old endpoints of the new walk are already connected in the preceding graph, every newly added edge is cyclic in the resulting multigraph. Indeed take any old path back and use the new edge copies in their walk order. This gives a closed trail. If the endpoints are in different components, their addition reduces the component count. At most \(c-1\) additions in this class can therefore fail the first test. Mark the records used in those additions exceptional. We retain their edge copies even when some become cyclic later.

## 4. Protecting all the middle sites at once

On every used prefix keep just the sites of coordinates
\[
                          [100R,p_i-100R].
\]
First, at a site of this interval, any path of length at most \(30R\) in X stays off B and all its visits to the **same original ear** have coordinate displacement at most the cost paid. This is the [shortest-ear argument](ear_restart.md#1-a-protected-geodesic-inside-the-ear) at the present margins. Until the first shortening between consecutive ear visits, reached coordinates lie in \([70R,l_i-70R]\). A shortening off B must span more than \(l_i-t\), since otherwise it gives a shorter qualifying ear. This is impossible from such a coordinate, even when returning to one of the ends. A first B visit elsewhere gives the qualifying ear made from the prefix to the last ear visit and the remaining tail, of length at least \(70R\) and at most \(l_i-40R\). This is again impossible.

For a selected contact let v be the maximizing remaining length in §3. At the tips of the two new prefixes, when there are two, both residual lengths are at least \(v-10R\) by (3). Every kept point of **either** new prefix therefore has remaining length greater than v. In particular it has none of the two types of contact at that step. When there were no contacts this is automatic. Since no path of length at most \(30R\) can go via B, this proves simultaneously that a kept point has X-distance

* greater than R from all earlier installed sites,
* greater than \(10R\) from the whole of any other ear still available just before this step, including its possible paired ear.

The connector used in its own step stays farther than R as well. Otherwise the kept point would reach its own prefix tip within \(11R\), contrary to the displacement check. Every later connector is within distance \(5R\) of some later ear, since a second-type connector has length at most R and a first-type one has both ends on the newly used ears. Thus later connectors stay farther than \(5R\) from earlier kept sites. This is why the two contact thresholds differ. The argument also covers a later path ending at an old site and an intersection of two chosen connectors.

Tile each kept portion with consecutive d-edge intervals, leaving fewer than d edges unused. They are X-geodesics by the displacement check. The original open sites of each such tile have degree two in the final multigraph. Every successful replacement avoids the whole working graph apart from the sites of its own tile, by separation and the displacement check. Windows on the same prefix admit simultaneous choices: meeting open portions would join their extreme ends in fewer than \(2d\) steps while the coordinate difference is at least \(2d\). Different prefixes are already separated. Thus **all** successful tiles in this color are independent at the level of open supports.

The tests on a prefix in any one residue class of tile index modulo eight have disjoint closed \(3d\)-neighborhoods. A contact would join sites at coordinate distance at least \(7d\) by a path of length at most \(6d\). Neighborhoods from different prefixes are disjoint even without this thinning. Consequently the total length of failed tiles in this color is at most \(8 F_d\).

## 5. The accounting takes place on genuine cycles

Give value \(\mu/2\) per edge of a successful tile and \(-1\) per other edge copy. Every simple circuit of the multigraph has negative value. A digon uses two fixed copies. A circuit using a successful tile uses the entire tile by the degree-two property. Its physical vertices are distinct apart from its closure. The fixed pieces give ordinary arcs, and all variable portions can be installed by §4. Each variable interval has integer upper end minus twice its lower end at least \(\mu d/2\). Thus nonnegative value would supply an interval reaching twice its bottom, hence a power of two, on **one genuine simple physical cycle**.

For one color with \(m'\) records the total fixed edge count is at most
\[
                        G=|E(B)|+220 R m'+8F_d ,
\]
including both prefix margins, terminal remainders, connectors and failures. Use a uniform binary even set with a separate bit for each fixed copy. Each cyclic edge occurs with probability \(1/2\) by toggling a circuit through it. Other edges never occur. Decompose the even set into circuits to sum the preceding inequalities. Thus the number of cyclic successful edges is at most \(2G/\mu\), and all cyclic edges number at most \(3G/\mu\). Every nonexceptional prefix was added in full to this cyclic part by §3.

Let Z sum the nonexceptional original lengths across the five colors. By (4),
\[
              Z\le\frac9\mu\big(5|E(B)|+220 R m+40F_d\big),
                       \qquad m\le Z/L+10(c-1).
\]
Since \(R\le\mu L/10^6\), substitution and absorption give (2) and (1). The common failure bill has been used only a fixed number of times. No walk or parity representative was itself tested for a dyadic price.

## 6. Local bills and stronger clearance

One may replace \(F_d\) throughout by the same packing bill restricted to sections on the specified ears whose every site has distance **greater than \(30R\)** from B. In each of the five colors, all tested sites from one record are farther than **R** from all tested sites of every different record. These are X distances. In particular arbitrarily many d-sections along a single long prefix can be charged without requiring two records to share a ball of radius \(R/2\) in the same color.

On a connected base one can also enforce clearance from B at **each record's own length**. Change the margins on record i to \(100R_i\) where \(R_i=\lfloor\mu l_i/10^6\rfloor\). The self-displacement check in §4 works up to \(30R_i\). The collision thresholds in §3 still use the common R, and all mutual separations remain valid. In §5 use \(220\sum_i R_i\) as the fixed margin and connector cost, absorbed since all original lengths belong to Z. On a disconnected base this strengthening applies to the nonexceptional records, keeping the old margins on the at most \(10(c-1)\) others. Their fixed portions still cost \(220R\) per record in addition to their actual failures.

For a larger fixed collar than \(3d\), increase the threshold on L so R is larger than a sufficiently large fixed multiple of that collar, use correspondingly more tile colors, and adjust the numerical coefficients. The contact comparisons are unchanged.

## 7. A large forbidden base can have a sparse paid part

Let A replace B for the definition of ears and all the separations. Suppose \(B\subseteq A\) and every site of A has a path in A to B of length at most t. One may use the same bounds (1)–(2) with \(|E(B)|\) and \(c(B)\), irrespective of \(|A|\). Keep A as the full forbidden set defining distance, contacts, clearance and all ear choices. At the start of each color use as the initial graph just B and one path of price at most t in A to B for each of the **actual ends** of its records. Thus both ends are present in the paid graph. It has at most \(c(B)\) components. The second-type test uses \(\Gamma-V(A)\). The unchanged proof charges at most \(2tm'\) extra fixed steps, already covered by \(220Rm'\) using the margins before that rounding. This also applies with just the endpoints needing these paths, and allows fixed connecting subgraphs in A that are not induced.

If every ear is shortest among **all ears with at least one open site** at its start, then no first-neighbor separation is needed. Remove only the conflicts \(y_j=x_i\). Indeed the three paths used for (3) still have at least one open site after loop erasure, by their two end incidences. They qualify by length alone, including at a shared ordinary neighbor. In this version one may keep t as the allowance for reaching B inside A without requiring any cutoff in the choice of ear. The displacement test also works, since all proposed shortcuts there give a new ear with an open site. If only the two assertions of this section are needed, no long record must be tested at a particular **prescribed first edge**. An arbitrary restriction to one first edge could invalidate the displacement check at a shortcut back to its start.

## 8. Direct use on missing rows of the low unions

Suppose X is 2-connected. Use one common B with at least two sites. Take different requesting sites x of B with the following hypotheses, as in [the four-case calculation](cheap_branches.md#1-the-test-at-an-internal-site). Here \(t\ge3\), \(L\ge10^9(d+t)/\mu\).

* An empty site has an X neighbor off B but no B ear of length at most \(4L\) with an open site.
* At a low site for this test, there is no B ear from x of length in \([t,4L]\). Take one connected component of the open union of all B ears from x with open sites of price below t. Restore the labels in B and the actual edges used by these ears at this component, denoting the graph by \(F_x\). We select at most one such component at a site and require the selected open sets to be pairwise disjoint. Pick one open site v of \(F_x\) missing an X incidence.

Use A consisting of B and these full low-union graphs, with the restored incidences. Its sites are within t steps of B **in A**. Every indicated empty x and every chosen v has a nontrivial A ear, and its shortest such ear has length above L.

To prove this, first consider at v any simple path of price at most L to a different A site w, internally off A, beginning with a missing incidence. This includes a direct missing edge. Such a path would create a B ear from x through the missing incidence of length at most \(L+2t\), as follows.

* If w belongs to B, take an x-to-v prefix of a cheap witness when \(w\ne x\). For \(w=x\) use instead the other end of a cheap witness; the new ear starts with that missing edge or path from x to v.
* If w is ordinary in another selected \(F_{x'}\), join the prefixes to x and \(x'\) from the two different components. These prefixes stop at their first labels and have disjoint ordinary sites.
* If w is ordinary in the same \(F_x\), use one cheap witness through each of v,w. In their union fold just the labels other than x into one site q. There are disjoint paths from \(\{v,w\}\) to \(\{x,q\}\) by Menger. Indeed after any single loss a surviving one of v,w is still joined along its own witness to a surviving end. Trim at the first label and restore the true q incidence. The summed cost is at most the edge count of the two witnesses, hence below \(2t\). Their open portions are in this one selected open component and do not meet the new path except at its ends.

In all cases the B ear is simple and has a nonempty open part containing v. It must cost less than t, by the denied price range. Its open part meets the selected low union at v, so the missing edge would already be present. This is impossible. In particular a missing neighbor of v is outside A. Every nontrivial A ear from v starts with a missing incidence and has length greater than L. Such an ear exists: continue from the missing neighbor in \(X-v\) until first hit on A.

At an empty x, no selected \(F_{x'}\) contains an ordinary neighbor of x. Otherwise extending to \(x'\) gives a prohibited B ear, since \(x\ne x'\). Thus an X neighbor off A exists. A nontrivial A ear from x of length at most L either already ends on B or extends through a selected open component to its different requesting label at cost below t extra. Both contradict emptiness. Again use 2-connectivity to find an A ear. This proves the assertion.

The starts x and v for these new shortest ears are distinct. Thus the number of the indicated empty sites and missing rows combined is bounded by (1), with **only the sparse original B** on the right. The failed sections may be required to be at distance greater than \(30R\) from all of A. The incidence restoration is essential. A path ending in an unrelated part of an additional large base need not give the required B ear through a missing edge.

## 9. Different historical bases with a common short approach

One can omit most edges of every historical base. Here is the precise condition. Let X be 2-connected, and use a test scale L. At each different site v in a list fix a local subgraph \(M_v\) containing it. Call incidences of \(M_v\) at v served, and all other X incidences there unserved. Require at least one unserved incidence. Assume that

* no simple path of length at most \(3L\) starts through an unserved incidence at v and reaches \(M_v-\{v\}\), allowing a one-step path,
* a common subgraph A contains every v and the **other end of each served incidence there**,
* for every \(w\in V(A)-\{v\}\) there is a path of cost at most T from w to \(M_v-\{v\}\) in \(X-v\),
* a paid \(B\subseteq A\), with at least two sites, is within A-distance T of every A site.

The third condition makes no restriction on which initial path this approach intersects, and the approach itself need not stay in A. Suppose \(L\ge10^9(d+T+1)/\mu\).

Then (1) applies to the number of listed sites with this paid B. Indeed any path through an unserved incidence reaching a different site w of A in cost below L could first be made simple, then extended by the third condition, avoiding v after its departure. Loop erasure keeps its first edge. This would contradict the first condition. In particular each unserved neighbor is outside A. A nontrivial A ear exists by 2-connectivity, and every such ear starts through an unserved incidence by the second condition. Hence its minimum price is at least L. Apply §7, using t equal to \(T+1\) as the access allowance and the shortest nontrivial ears. The failure packing is on true X sections far from A, with the same clearance as in §6.

For the two kinds of sites in §8, use the site's own historical base \(B_i\) for \(M_v\) at an empty site and use \(B_i\cup F_x\) at a missing v. At an empty site require no missing direct edge to the local base, as holds in [case 3](cheap_branches.md#1-the-test-at-an-internal-site). The first condition at a missing v follows from the two-witness proof of §8 with no other low graph included, provided \(2t_{\rm low}\le L\), with \(t_{\rm low}\) the low-price threshold there. A first hit on the local base, including an omitted old tail, already suffices. No other branch must have that tail in its base.

## 10. Active prefixes suffice at the original generator threshold

In particular, take a single initial path B and the histories at **one fixed positive depth** j of [restart spacing](restart_spacing.md#1-a-tree-of-choices). Use its notation for the ear threshold t, the fixed depth bound h, displacements \(H_i\) at long steps and the \(t-1\) consecutive active sites I on the current ear in a history. Call its actual ancestral base \(B_i'\) in this paragraph. Test the active sites by [the four cases](cheap_branches.md#1-the-test-at-an-internal-site) at generator threshold L, with \(t=o(L)\). Use the case-3 missing rows and one missing site at each of the separated incomplete case-4 tests. The latter have disjoint open sets within one history. Their ordinary sites are within \(2t+1\) steps of their requesting positions off all previous bases except at the requesting positions. One can use the requesting low path through each particular site for this access. The sets used in different branches need not have disjoint label lists.

Form A by taking the following **union** in X.

1. Keep B. In each history keep the successive prefixes leading to the next start along that history. On the current ear continue just through the end of I and one additional edge. These are the actual backward access paths of the spacing proof, with one final extra step. For an ear ending at that extra step no further edge is required.
2. Keep all chosen low graphs in full, including their low witness edges right up to their actual labels. A label may be on an omitted tail. Its access to the requesting position is nevertheless a path of length at most t, along the low witness.

Every A site reaches B in A at cost at most
\[
                      T= 2\sum_{\rm long\ levels}H_i+
                                           (h+4)(t+1).           \tag{5}
\]
Each local \(M_v\) is as in §9, using the **whole** ancestral base of its branch, not just its prefixes. The served incidences are present at v in A: at an empty site these are the two steps of its own current ear, and at a selected low graph they are all its own tested edges.

Here is the access avoiding v. For a site in its own \(M_v-\{v\}\) use the trivial path. In another low component of the same history, use an approach to its requesting position following the low witness. Its ordinary sites are off the base and the other selected open components. That requesting position cannot be the empty site tested in case 3. A remaining site in its own prefix is already on its base.

For another branch let \(B_0\) be the last common base of the two chains. The tested v lies off \(B_0\), within \(2t+1\) steps of its own I in \(X-V(B_0)\). Its distance there from the **entire opposite backward access** up to \(B_0\), omitting the last hit, is greater than \(10t-(2t+1)\) by [the stronger spacing conclusion](restart_spacing.md#3-the-largest-intervening-displacement). This applies to every possible end site in the opposite I. The single additional step on that ear cannot reach v either. A low witness in the other branch reaches that opposite I at price below t, with its open part off both the other ancestral base and \(B_0\). It too avoids v even if the starting label belongs to \(B_0\), in which case one could already stop there. Thus every w in the other branch of A reaches \(B_0\subseteq M_v\) avoiding v at cost at most (5). This also proves that the tested sites across branches are different. Site coincidences on the installed **prefixes** above \(B_0\) need no separation, since every such site belongs to \(M_v\).

If \(L\ge10^9(d+T+1)/\mu\), (1) now pays all these missing rows across the whole depth from the single original path and one packing of failed d-sections. The full ancestral tails have **no cost**. The inequality on T holds, for example, by shrinking the displacement candidates in [the schedule](restart_spacing.md#1-a-tree-of-choices) by a sufficiently small fixed factor depending on \(\mu,h\), when all ear prices are at most \(4L\). Indeed \(\sum H_i\le h\max H_i\); the original ratio between successive displacement scales, and the divergence of \(H_i/t\), are unchanged by a fixed factor. The permission to shrink these candidates also requires updating the fixed coefficient \(c_h\) in the price budget. The test distance d still must be at most a sufficiently small fixed fraction of L. This last scale requirement remains separate from the spacing proof.

[Finite checks](expander_ear_bill_checks.py) exercise all three kinds of prefix installation, 7,565 cyclic edge occurrences, 3,483 protected sites, 1,984 unfolded pairs of low approaches and 2,002 checks with omitted shared tails. [Receipt](expander_ear_bill_checks.txt). These are synthetic geometry tests with smaller margins, independent of the dyadic hypothesis. See also [the inward-domain alternative](expander_inward_cones.md) for a stronger scale transfer on true shortest returns.
