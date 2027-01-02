# Repeated branching from a bounded number of terminal prices

2 January 2027 UTC. A path in a cheap terminal passage need not be a geodesic. Starting with its internal sites, we obtain branching by actual ears of a lower price scale t or force many independent mixed-incidence tests. We use [the bounded-price tree counts](cheap_tree_count.md), including their convention for B, Q, I, \(B^-\), R, h, r, t, k, and the price cap \(C_h r\).

## 1. The test at an internal site

Let X be simple, 2-connected and dyadic-free of order \(n\le 2N\) under strict numerical one-defect comparison. Put \(D\ge t\ge 10\). Write \(z=z(X)\) for its number of low vertices and \(\tau_D\) for the codimension of the D-short cycles. Fix an internal site x of the latest ear Q. The same test is also allowed at an internal site of the initial path when B is just that path. In either case x has degree two in B. Throughout, a B ear from x must have a **different** other B end and all its open sites off B. At a chord require it absent from B.

Use one of the following outcomes for each x, in the stated priority order.

1. There is a B ear from x of length in \([t,4D]\). Choose one, with first ordinary vertex \(w_x\) off B.
2. There is an extra edge from x to B. Use it as one short power record.
3. There is no ear from x of length less than t. If x has degree two in X charge an original low site. Otherwise charge the parity test at x on its two B edges.
4. There is a proper ear through at least one ordinary vertex from x to B of length less than t. Use the low crossing component below.

In case 3 every simple cycle through length D has zero on that parity coordinate. A mixed turn would depart through an unused edge and meet B again at a site distinct from x, giving a prohibited ear. This is tested on the whole physical X.

### Low crossing component at x

Use all B ears from x with at least one open vertex and length below t. Take one component U of their union after deleting B, and restore its incidences **in that union** to B to form F. Every edge of F has a witnessing cheap path in F, since such a witness is connected off B. Regard x as the first color and all other B sites as the second color. There are no crossing prices in \([t,4D]\). As in [the low-union proof](sphere_crossing.md#2-the-low-crossing-component), after folding only the second color all through paths in F cost less than t, since \(4D>3(t-1)+2\). In particular each proper path in F between **any two distinct labels** has price at most \(2t\). If neither end is x, reach its open part from x to first hit through U and follow each continuation separately.

Fix a neighbor \(w_x\) of x in U. Each ordinary vertex of U is at distance at most \(2t\) from \(w_x\) **in U**. Indeed a witnessing path takes it within t steps to an inward neighbor of a second-color label. A path in U from \(w_x\) to this neighbor has length less than t by the proper x-to-label bound. No travel through a label has been used in this estimate.

If an ordinary vertex of F is missing an X incidence, choose one such v. Parity on the F edges at v vanishes on the D-short span. As in the trace proof cited above, a short cycle making a mixed turn would give either a crossing or a same-color trace (including an internal cycle), usable by splicing at a common edge of a cheap path in F. The new price is at most \(t-1+D\le4D\), so is still below t. It still uses v and hence the missing incidence should already occur in F. Parallel incidence records after folding have their original X edges on restoration.

If all ordinary incidences are present but there is an original X-low site in U, charge one. Otherwise all U sites are full. For \(|U|+1<N\), fold **all** labels together. A duplicate yields a price-two path. Without a duplicate the new apex has degree at least two and all U sites have degree at least three. Thus the strict one-defect test gives a dyadic cycle. It must open to a path between different actual labels, since a same-label cycle would be genuine in X. This gives a short power record of length at most \(2t\). The exceptional orders \(|U|+1\ge N\) cost at most four occurrences in any list with disjoint open sets, since \(n\le2N\). The proof never assumes that a power record itself has x as an endpoint.

## 2. Charging one round

Use the conditions of [the tree count](cheap_tree_count.md) at a node after j ears, \(1\le j<h\), with \(t\le r/k,\ D=t\). Take I to consist of the first \(t-1\) open sites of the newest Q. It is enough to test these sites. Ignore small t in the following estimates. A **child** is made by adjoining one of the selected ears in case 1 to this node's B. Every child has its own copy of the choice of B, and no sibling is placed into that copy.

Fix \(L=40(h+1)t\). For cases 1 and 4 separately keep a maximal sublist with first ordinary neighbors \(w_x\) mutually at distance greater than L in \(X-V(B)\). Each selection accounts for \(O(k^3)\) starts in its case by [the tree bound](cheap_tree_count.md#2-local-leaves) applied in a ball of radius L. For case 4, the chosen U are disjoint by the \(2t\) bound. All contacts in their lists are accessible from I with the needed cost at most \(5t\) before any old label, via x itself. The case 2 records are direct, and the same edge may be charged at most twice.

The selected short powers, including the direct edges, number \(O_h(k^4\ln(2t))\) at this node by [the two-level bound](cheap_tree_count.md#3-short-powered-paths-on-the-current-and-older-levels). Use all the selected case 1 records as children. Writing \(b_j\) for the number of nodes at level j, summing over that level gives
\[
          \frac{b_j t}{k^3}\ll_h
                   b_{j+1}+b_j k^4\ln(2t)
                    + b_j + z+\tau_t+1 .                         \tag{1}
\]
Here we assume the separation at the first step specified in §3. We justify the shared rank and low-site terms carefully.

At one node take as test graph J the interval I on Q with a single additional path edge at either end, together with all the selected case 4 graphs F. Those extra edges give both Q incidences even at the first and last sites in I. Each F meets the path at least at its requesting site x. Thus at most one connected component per node is needed. In case 3 the tested site cannot have any F incidence. Such an incidence at x on a cheap path from another start would give a short B ear at x. A selected missing-incidence site inside a case 4 graph has exactly its F edges in this union within the node. Provided that no other node adds an incidence at the tested sites or identifies two of them, all the tested parity rows at this level are the actual J rows in the union J over all nodes.

The [selected-row rank calculation](geodesic_rise.md#3-testing-a-subset-of-the-incidence-rows) bounds their number by \(2(\tau_t+b_j)\). Similarly actual X-low sites cost at most z across this level. Crucially we divide the demand by \(k^3\) **once** for the separated sublists. Asking for the parity of several different paths through one exposed site would not give (1).

## 3. Separation across a whole tree

The first step uses \(D=r\) at a geodesic P and retains a family of ears of length between t and \(4r\). Their first ordinary neighbors must be at distances greater than L from one another in \(X-V(P)\). At every later step start at an internal site of I, and keep the family specified in §2. For several roots require that their entire \(10(h+1)r\)-neighborhoods are disjoint.

To check the claim about different nodes in §2, take the last common node of their chains, with graph \(B_0\) already constructed there. After opposite choices of children with starting neighbors w and \(w'\), every later graph on its chain contains \(B_0\). Every tested vertex at a later node is **off** \(B_0\), since it is either internal to the newest ear or inside a new open U. Within \(X-V(B_0)\) it is at distance at most \(5(h+1)t\) from its own w. Indeed one reaches I in the first chosen child by its first t steps, even if the rest of this ear is very long. Later choices start at I sites, and the ordinary vertices used in an F are within \(2t\) of its chosen neighbor. Every edge of the new test graph J has at least one endpoint either among those same nearby sites or one step farther away off \(B_0\), since the only additional edges on I are the two end steps and an F incidence always has its open foot. The possibly remote labels in \(B_0\) contribute no tested sites. Thus a common tested site or even an extra J edge there from the other choice contradicts the separation of w and \(w'\). This also gives disjoint open U across nodes. Distinct roots meet none of these issues by the stated neighborhood condition.

In particular a tail of a **first** chosen ear could go far beyond the restricted neighborhood in \(X-V(P)\). That tail belongs to the base for future tests, but its edges away from I are not put into the rank test. The bound does not require packing the complete ears at different nodes disjointly.
