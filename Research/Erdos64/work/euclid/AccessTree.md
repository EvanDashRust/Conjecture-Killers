# One access tree for every contact at a price level

2 January 2027 UTC. The proof combines [PathVariation](PathVariation.md), [AccessCosts](AccessCosts.md) and the physical string calculations of [Vivian 955](https://github.com/EvanDashRust/Conjecture-Killers/blob/5d6900aad0abbc3073b71ae843ff80e3b2d77832/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-955.md). No signed, expansion, minimum-order or forbidden-cycle input is needed here.

## 1. The joint cost is permanent

Use a finite undirected graph C and true distinct poles s,t, with nonnegative costs. Write \(\mu(x)\) and \(w(e)\) for the least costs of simple terminal paths through the indicated site or edge, respectively. Define \(F_a\) on the sites of age \(\mu\le a\), with all edges there. Restrict attention to sites of finite age. For distinct such x,y, let \(\tau_{xy}\) be the minimum total cost of two disjoint paths from x,y to opposite poles, stopped at the first pole, trivial if starting there. The paths exist by the two-approach argument. They are chosen in **all of C**.

**Claim.** Along each of the two paths in any joint optimum, moving outward from x or y toward its pole, all site and edge ages in alternating order are weakly decreasing. In particular
\[
                    \tau^{F_a}_{xy}=\tau_{xy}
             \quad\text{whenever } a\ge\max(\mu(x),\mu(y)).
                                                               \tag{1}
\]
Even the union of the edges used by paths of price at most a suffices. The two contacts can be used at their own individual ceilings.

Add a fresh two-step path \(x,h,y\) with total cost L larger than the sum of all old edge costs plus one. The minimum cost through h is \(L+\tau_{xy}\) by the disjoint-path meaning of a simple traversal. All old finite ages are unchanged. Every optimal pair now lies on a minimum path through h. By unimodality in PathVariation §4, ages in both directions away from h are weakly decreasing, including edge ages by subdivision. On leaving x or y outward they cannot exceed the respective old age, so even a previously infinite age cannot occur there. The added path is only a test of the metric. No physical degree or dyadic conclusion uses the addition.

More generally if the total price of the two approaches is \(\tau_{xy}+b\), the **sum of their two outward rises** is at most b. On the augmented s,t path the total upward budget is \(L+\tau_{xy}+b-\mu(s)\). The net climb to h is \(L+\tau_{xy}-\mu(s)\). The remaining budget pays all falls before h and rises after h. They include both outward rises. If necessary increase L first so it dominates all old edge costs plus b as well, which excludes formerly infinite ages on the two approaches. This is a charge for two simultaneous approaches in one graph.

## 2. The triangle test and exact arm lengths in the tree

In this section use positive unit edges and at least three sites of finite age at the current threshold a. Use all such sites in \(F=F_a\). Its edge heights are the original ones: for xy in F,
\[
                                w(xy)=1+\tau_{xy}.              \tag{2}
\]
Indeed an optimal pair of approaches cannot use the edge between its starts. Conversely the two tails of a path using xy are an admissible pair. Use (1) for the same identity inside F. In particular \(w(xy)\le a+1\) by the two-witness mean-cost bound. Every site in F has at least one edge there, and every nonpole has at least two.

For each site z put
\[
     b_z=\max_{xz\in E(F)}w(xz),\qquad
     \lambda_z=\max_{x,y\in F-\{z\},\ x\ne y}
                      (\tau_{xz}+\tau_{yz}-\tau_{xy}).
\]
Then the **exact identity** is
\[
          \boxed{
               \lambda_z=
                 \begin{cases}
                  \max(\mu(z),b_z-2)&z\notin\{s,t\},\\
                  b_z-2&z\in\{s,t\}.
                 \end{cases}}                                  \tag{3}
\]

### Upper bound

Fix optimal disjoint approaches for x,y. Suppose first they miss z, so z is an ordinary site. In the split-vertex two-sink flow network of AccessCosts give z capacity two, other sites capacity one. The first solution is the disjoint pair. The second sends two units from z down the opposite tails of a minimizing path through z. This costs \(\mu(z)\). Start the two flows before the internal capacity arcs and end at the two poles, using the specified terminal arcs. The first solution uses no z arc. The second visits z only as a source.

Take the signed difference of the second and first solutions. Direct each surplus forward and each deficit backward with its integral multiplicity. This is a flow from z of value two to x and y, one unit each. Take a simple unit path to one of the two targets in this difference, add its signed change to the first solution and subtract it from the second. Every changed arc remains between its two old values. The two new flows have one unit from z each and one of x,y. Each uses z exactly once after erasing any cycles: in the original solutions no edge entered z. Thus both are feasible disjoint pairs with ordinary unit capacities, and total price has not increased. This gives
\[
                       \tau_{xz}+\tau_{yz}\le\tau_{xy}+\mu(z).
\]

Otherwise z lies on one of the optimal approaches, say at distance u from x. Work in F by (1). Trimming gives \(\tau_{yz}\le\tau_{xy}-u\). Take the last edge vz on this x,z prefix and a minimum-price s,t path containing vz. This path lies in F by (1) and (2), even if the edge itself costs a height of \(a+1\). The first point of that path along the x,z prefix occurs after at most \(u-1\) steps and differs from z, since v was reached before z. Use its two disjoint outer tails with z and prepend the x approach. The two tails together cost at most \(b_z-1\). Hence \(\tau_{xz}\le u+b_z-2\). This proves the upper bound in both cases. At a pole the second case always applies.

### Lower bound

At an ordinary z take its two neighbors x,y on a cheapest witness. Both incident heights equal \(\mu(z)\), and the two outer tails from x,y cost \(\mu(z)-2\). Equation (2) therefore gives \(\lambda_z\ge\mu(z)\).

Choose x with \(w(xz)=b_z>\mu(z)\), and y a neighbor of z on a cheapest witness through z. This x is absent from that witness: otherwise using xz instead of the intervening segment gives a path of price at most \(\mu(z)\) through xz. Use xz to reach z and then the witness flank away from y, and from y the opposite flank. Thus \(\tau_{xy}\le\mu(z)\) and \(\tau_{yz}=\mu(z)-1\). This gives \(\lambda_z\ge b_z-2\), also if z is a pole. At a pole with \(b_z=\mu(z)=d\ge2\), take x,y at distances one and two along a shortest path from z. Then \(\tau_{xz}=d-1,\ \tau_{yz}=d-2,\ \tau_{xy}\le d-1\). If \(d=1\) and F has at least three sites, a pole with only the direct terminal edge could not have a path in F through another site, so \(b_z>d\) there. This proves (3).

## 3. The common metric

For any real \(m>a\), define on all sites of F
\[
                  D_m(x,y)=m-\tau_{xy}\quad(x\ne y),\qquad
                  D_m(x,x)=0 .
\]
Then \(D_m\) is a tree metric with all named sites leaves, and the length of the pendant segment at each named site is
\[
                                  (m-\lambda_z)/2.             \tag{4}
\]
Indeed the distances for distinct sites are positive. The triangle inequality is strict by (3) and \(\lambda_z\le a\). The four-point maximum condition follows from the four-point minimum of the \(\tau\) sums in AccessCosts §3. Here is a direct finite construction. Keep one named root r, and for each other name x take a segment of length \(D_m(r,x)\) from that root. Identify their initial portions through
\[
           h(x,y)=\tfrac12(D_m(r,x)+D_m(r,y)-D_m(x,y)).
\]
The four-point inequality says \(h(x,z)\ge\min(h(x,y),h(y,z))\), so at each distance from the root these identifications are transitive. The resulting tree realizes the distances. Strict triangles make the names leaves. The distance from z to the first branching point is the minimum over other x,y of its distance to their joining segment, giving (4). For \(m=a\) the construction allows zero lengths and coincident names, giving a pseudometric. For just two names use one interval with the indicated distance.

For fixed m and increasing a through m, the metrics restrict **exactly** on all older names by (1). On a fixed old set changing m by \(\delta>0\) just extends every leaf by \(\delta/2\). The new vertices first appearing at m do not require a new branch outside the old tree. In fact on an attaining path their one new excursion has price \(m-\tau_{xy}\) for its two older ends x,y. Its incident edges, including the first and last, all have height m. By (2) in \(F_m\), their lengths in \(D_m\) are one. Their sum equals the endpoint distance. Consequently they run in order **along the existing tree segment**, and their images are fixed by that segment even when different physical vertices coincide. Use the previous attained level for a so that every vertex of the excursion is indeed new or an endpoint. This describes all births above the initial minimum.

## 4. All owners on the same tree

Take m to be the least actual price visiting a site off \(F_a\). Every proper passage from x to y off that hull costs at least \(m-\tau_{xy}\) by true access. For each connected outside owner, or for all of them at once, the graph consisting of their ordinary sites, actual contacts and edges touching those ordinary sites admits a map to the tree in §3, fixing the contact names and moving by at most one on every ordinary edge. No intercontact edge of F is included.

To see this, every path between two contacts costs at least their tree distance: split at contact visits and apply the triangle inequality after the individual excursion bounds. Extend the map one ordinary site at a time. For each already mapped site use the closed tree ball about its image of radius its graph distance to the new site, ignoring infinite distances. The balls pairwise meet by the maintained distance inequalities. They have a common point: root the tree, take the deepest nearest-to-root point of the balls and use pairwise intersections along the paths from the root. Assign that point. This maintains all pairwise inequalities. The same map therefore works on paths in different owners, even at a repeated contact.

On a passage of price q between contacts x,y the nonnegative slack is exactly
\[
                            q+\tau_{xy}-m .
\]
It pays the sum of edge losses under this map and the excess of the image walk over its endpoint distance. At slack zero every mapping just constructed sends the path at unit speed along its tree segment. At slack at most b it stays within \(b/2\) of that segment, since visiting a farther point costs twice that extra distance. By PathVariation §7, the minimum slack on any proper passage through an outside site v, allowing any pair of that owner, equals \(\mu(v)-m\). Thus the map and the excess calculation are simultaneous even when the minimizing pair changes.

## 5. Lock separation

A degree-two ordinary site of F has \(b_z=\mu(z)\), hence a pendant segment of length \((m-\mu(z))/2\). In particular for different locks c,d every outside passage between them pays at least
\[
                     \frac{m-\mu(c)}2+\frac{m-\mu(d)}2
\]
plus the actual middle distance between the two pendant ends in this tree. At a lock and any other contact z one has the same inequality replacing \(\mu(d)\) by \(\lambda_z\). This includes the age bound of V954 and restores the whole intervening distance in the single-string case. Off the tree, true vertex stars must still be checked in physical space. The map need not be injective even on the entire first new layer.
