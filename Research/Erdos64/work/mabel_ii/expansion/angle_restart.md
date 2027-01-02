# Restarting a long turn after a failed short return

2 January 2027 UTC. We obtain the hanging-arm outcome of [the active return calculation](radial_active_return.md) at **every polynomial scale**, allowing a change of the rail and an enlarged connected set of labels. There is no assumption \(n\le D^{1+q-\epsilon}\). Each restart creates many separate balls at almost the original scale. The actual vertices and all enlargements are recorded. The price at the far end of a hanging piece may still be small.

## 1. Statement and scales

Work under the [connected-label hypotheses](angle_cluster.md#1-hypotheses-and-the-first-hit-test). Fix \(a,\rho,\epsilon\in(0,1)\), k and a sufficiently large fixed g. Begin with a geodesic of length \(D\ge n^a\) off a connected set \(Y_0\) of subpower order, both ends adjacent to \(Y_0\). The single-site case is included. For some \(0<\theta<\min(\rho,\epsilon)/100\), there is a connected enlargement Y and a geodesic P in \(X-Y\) with its ends adjacent to Y and
\[
       |Y|\le D^{2\theta},\qquad
                     D^{1-\epsilon}\le m=|E(P)|\le D .
\]
One may require \(m\ge D^{9/10}\) as well. Write \(A=\lfloor D^\theta\rfloor\). Use the clean interval and collars of [the signed test](angle_cluster.md#2-a-reserve-and-a-macroscopic-clean-interval) at m. Let C be the return core, the induced graph on all P sites and sites on simple paths in \(X-Y\) between two different P sites. In the component containing P, every component off C attaches to C at just one joint by [the two-approach property](../transversal.md#2-connecting-a-set-of-sites-to-itself).

At fewer than \(m^\rho\) clean starts x is there even **one** approach satisfying both of these properties.

* A simple path x to Y, internally off P and Y, of price at most A, traverses a connected open network U of order at most \(d_k\) with exactly two exterior sites and open part off P and Y. It can be replaced across that network with a unit change, with both resulting total prices at most A.
* The open network has a site in C.

An active arm through the much shorter R of [the transversal assertion](angle_cluster.md#3-many-actual-adjustable-approaches-into-the-labels) qualifies for the first requirement. Consequently at \(\gtrsim_k m/R\) separate starts such arms must enter true hanging components. After taking a sublist their joints and their open components are different. Section 5 records which folded and individual price tests are then licensed.

## 2. A second deletion inside an active approach

At a current geodesic of length m with current Y, suppose the conclusion on bad starts fails. For each of at least \(m^\rho\) such starts fix one witness, including its entire bounded network. Take starts separated by more than \(4(A+d_k+1)\) in P coordinates, retaining at least \(c m^\rho/A\). Their supports are disjoint off Y. Indeed every off-Y site of each support reaches its start in \(X-Y\) at cost at most \(A+d_k\), using the approach and the connected open network.

Use \(B=B_0\) of [the signed test](angle_cluster.md#2-a-reserve-and-a-macroscopic-clean-interval) at this stage and put
\[
                       L=\left\lfloor B/(100(A+1))\right\rfloor .
\]
We will have \(A^2=o(B)\). For witness i let \(a_i,c_i\) be the contacts of \(U_i\) in order, and \(F_i\) the prefix from \(a_i\) back to the start \(x_i\). Because its open set meets C, there is a P-return traversing the network. In particular both contacts are off Y and they admit disjoint paths to two different P sites in \(X-(Y\cup U_i)\). An entire P-return through an open site must enter and leave by the two contacts, since its ends lie outside. Paths here may have length zero.

As in [the single-deletion argument](radial_active_return.md#2-a-single-additional-separation-at-each-counted-start), some \(b_i\in V(F_i)\) gives
\[
 \begin{split}
    H_i&=X-(Y\cup U_i\cup\{b_i\}),\\
             L&<d_{H_i}(\{a_i,c_i\}-\{b_i\},V(P)-\{b_i\})<\infty .
 \end{split}                                                     \tag{1}
\]
Finiteness holds for every such deletion by the two disjoint approaches. Otherwise take one surviving connection of length at most L per deletion. In their union with \(F_i\) no one site blocks all connections from the two contacts to P, since that site would be on the prefix. By Menger there are two disjoint connections to P in the union, totaling at most \(A+(A+1)L\) edges, truncated at first hits. Their endpoints on P are within \(2A+L\) positions of \(x_i\) since every constituent site has such an access off Y. Inserting either price across the network gives a simple P ear or section between distinct P contacts, with price at most \(2A+(A+1)L\). Using the same P flanks over the window of these contacts and \(x_i\), the two choices contradict the clean test. The window and prices fit by the choice of L. This proves (1).

## 3. Reopening inside a private ball

Pick a source \(v_i\) and a shortest path \(G_i\) realizing (1), and let \(D_i\) be the closed ball in \(H_i\) of radius \(\lfloor L/5\rfloor\) at \(v_i\). The balls are pairwise disjoint as **sets of original vertices**. Indeed the ball at i misses the entire support of j off Y for \(j\ne i\). Otherwise that support leads off the i deletions to \(x_j\) on P at cost at most \(A+d_k\), violating (1). Consequently if two balls met, both routes to a meeting point would survive in \(H_i\). Use the other support to reach \(x_j\) to obtain the same contradiction since \(2L/5+A+d_k<L\).

For child i let \(Y'\) be Y together with its whole chosen approach and \(U_i\). This is a **connected** set containing all the deletions for \(H_i\). It adds at most \(A+d_k+1\) sites to Y, including \(v_i\). Every site of \(G_i\) is within X-distance \(30(T+1)\) of \(Y'\). One end belongs to \(Y'\), and the other is on P so has a path to Y of cost at most \(10(T+1)\). At any farther position the centered arc of radius \(2\lceil T\rceil\) exists and is geodesic in X. A shortcut would avoid \(Y'\) and contradict the geodesic in \(H_i\). The two flanks with the terminal approach and a path in \(Y'\) give a competing walk missing the T-ball around the center. An alleged T-short approach to a flank would be in \(H_i\), and the remaining parts of the walk are within \(10(T+1)\) of \(Y'\). This contradicts bisection.

Cut the first \(\lfloor L/1000\rfloor\) edges of \(G_i\) at all \(Y'\) visits. There are at most \(A+d_k+1\) such sites because \(G_i\) misses Y. One remaining consecutive segment has at least \(c L/A\) edges. Its ends can each go in X to \(Y'\) at cost \(30(T+1)\), stopping before the first visit. Use their last sites outside \(Y'\) as new ends. They are connected in \(X-Y'\), and a shortest path \(P'\) there has length \(m'\) differing from the segment length by at most \(60(T+1)\). This uses both the upper walk and the lower distance on the old geodesic. In particular
\[
                       c' L/A\le m'\le L/500                   \tag{2}
\]
at the scales below. The ends are distinct and each sees \(Y'\). These routes are chosen in the full indicated deletion, with no boundary restriction imposed by the ball.

The entire closed \(m'\)-neighborhood of \(P'\) in \(X-Y'\) is in \(D_i\). Reach the near end by at most \(L/1000+30(T+1)\) edges from \(v_i\) in \(H_i\), and use at most \(2m'\) further edges in a subgraph of \(H_i\). Similarly \(D_i\) lies inside the closed m-neighborhood of P in \(X-Y\), since \(v_i\) is within \(A+d_k\) of \(x_i\) before the further deletions. Thus the neighborhoods used at any one depth are disjoint and nested inside the parent neighborhoods. The Y sets can overlap arbitrarily. No multiplicity charge on an original shared label is required.

## 4. The finite iteration

Let \(t=\lceil4/(a\rho)\rceil\) and choose
\[
              0<\theta<\min\{\rho/100,\epsilon/(10t),1/(100t)\}.
\]
At depth \(j\le t\), \( |Y|\le |Y_0|+j(A+d_k+1)\le D^{2\theta}\). In the signed test \(W=O_{k,g,t}(D^\theta)\) and \(B\ge m D^{-\theta-o(1)}\). Consequently \(A^2=o(B)\), \(L\ge m D^{-2\theta-o(1)}\) and
\[
                        m'\ge m D^{-4\theta}
\]
for large D, uniformly through these finitely many steps. These checks use \(m\ge D^{1-4j\theta}\ge D^{9/10}\), starting at D and sustained by (2). All ambient subpower costs are smaller than every fixed positive power of D. In particular \(R=o(A)\), the center and endpoint tests fit and the displacement computations have a common range. The number of children is at least \(c m^\rho/A\ge D^{\rho/2}\) whenever a new step is required. If no node stops earlier, depth t has at least \(D^{t\rho/2}\ge n^2\) nonempty disjoint sets of actual vertices. This is impossible. The resulting node proves §1.

## 5. Where the activated material is, and the true endpoint tests

At the returned geodesic at least \(c_k m/R\) cheap activated approaches have disjoint supports off Y. Discard those at the fewer than \(m^\rho\) exceptional positions. The open network on each remaining approach belongs to a component V off C attached at a single joint x. It is traversed after that joint and before a first hit in Y, and this final portion stays in V until Y. Returning to C would have to repeat x. Thus x occurs on the approach, so the surviving joints and V are distinct. Each x can be reached from its corresponding P start off Y at cost at most R, internally off P. Drop components containing any original low site and those of order at least \(N-3\). These losses are \(O(z+1)\).

Apart from \(O(|Y|\ln(2n))\) such components, identifying all their Y contacts **separately on each individual component** gives a genuine ordinary graph of strict order, full except at the joint and the identified contact, each of degree one or two. Keep only the incidences meeting V. The [individual fold calculation](shared_far_fold.md#1-actual-groups) works with the following direct verification. A parallel pair after merging or a dyadic cycle meeting the new site gives a path of power length, allowing two, between two different Y labels. The interiors for different components are disjoint even when using their own joints. A repeated pair at the same power would double to a dyadic. A dyadic circuit at the same power would lift to one real dyadic cycle. Each fixed power therefore has at most \(2|Y|\) failures by 2-degeneracy on the label set of strict order. The ordinary degrees off the two poles are full. At either pole degree above two would violate strict comparison after possible pruning of a leaf at the other. Thus at most two different Y labels occur at a surviving component. We still have \(\gtrsim_k m/R\) such components since \(|Y|\le D^{2\theta}\).

For **each fixed actual** final label y of such a component, the proper x,y menu in V has no integer interval of width \(100W\) through price \(m/100\), with W chosen as in [the signed test](angle_cluster.md#2-a-reserve-and-a-macroscopic-clean-interval) at the returned m. Indeed let t be the clean position on P at the start of its approach, let u be the price through x and let l start such an interval. Choose a power \(\Pi\in[m/16,m/8)\). Take a connector to Y from a P tip j within W of
\[
                            t-\Pi+u+l+10W .
\]
Its cost e is at most W, and it is at least \(m/25\) earlier than t for large m. It misses the fixed prefix by geodesicity off Y. It also misses V before Y, since entering from C would require x. Use the actual Y path of cost \(f\le |Y|-1\) joining its label to y, allowing cost zero. Then
\[
                 6W\le \Pi-((t-j)+u+l+e+f)\le12W ,
\]
so a true power cycle results. This proof does not use a folded menu as if it had a fixed Y end. The bound does not assert that an individual such arm has polynomially large maximum.

[Finite tests](angle_restart_check.py) and [receipt](angle_restart_check.txt) check the disjoint-ball construction, the enlargement, actual price placements and depth budgets. The argument returns a possibly different Y and rail. In particular the additional puncture need not have the original degree properties of one deleted site.
