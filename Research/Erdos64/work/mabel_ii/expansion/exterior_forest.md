# One exterior forest pays all the retained passages

2 January 2027 UTC. This is the quantitative exterior counterpart of [acyclic incidence](label_forest.md). Take any family of nonoverlapping regions that have positive signed value on every required turn. We give a lower bound for the number of **different physical edges** in a cheapest exterior forest joining their labels. There is no degree charge for returns at one vertex and no penalty for reusing an edge on candidate routes across different tests.

## 1. The lower bound

In a finite simple dyadic-free graph G take regions \(Z_i,F_i,L_i\) as in [the incidence test](label_forest.md#1-the-actual-incidence-test). Let F be an arbitrary subgraph off all \(Z_i\), containing the label sites. There is no guard on the order of F. Assume that, for every pair x,y in \(L_i\), the i-th region gives a route of the following particular form with value at least \(w_i>0\).

* It is a path in \(F_i\) with a number of private subpaths replaced by variable edges. The path endpoints are x,y. All possible interior traversals of the variable edges are off **all** exterior labels and meet each other and the fixed parts only at the indicated joins of the path. An interior path may have several prices. For every variable edge require a whole integer interval of genuine lengths with independent choices.
* Each frozen edge has value \(-1\). Each variable edge has value \(u-2l\) for a supplied integer interval \([l,u]\). The route value is the sum. In particular, fixed internal visits to other labels are allowed.

By [the weighted incidence proof](label_forest.md#4-a-finite-weighted-test-for-arbitrary-lists) one can take
\[
                    w_i=\gamma D_i-\eta M_i-C_\eta(k_i+z_i)
\]
when positive. Under [the separate fixed-ratio test](label_forest.md#1-the-actual-incidence-test) with \(A_R\) sufficiently large one may take \(w_i=\gamma D_i/2\). Actual measured intervals can be used directly without a comparison cutoff.

Construct J from F by adding a distinct vertex i joined to all \(x\in L_i\), one incidence per label. Let \(C_i\subseteq L_i\) be the labels on cyclic edges of this star, that is, edges lying on some simple circuit of J. Write \(\sigma(F)\) for the least number of edges in a subgraph of F retaining, among the labels, all the connections present in F. Equivalently take one minimum Steiner tree on the labels in each component of F, counting an empty tree for a single label. Then
\[
             \boxed{\displaystyle
                 \sum_i \tfrac12 |C_i| w_i < \sigma(F)}          \tag{1}
\]
if at least one \(C_i\) is nonempty. In particular when F is connected all incidences are counted and \(\sigma(F)\le |F|-1\). Here \(|F|\) denotes its order.

Replace F in J by any such forest, retaining the stars. The sets \(C_i\) do not change. Indeed a return avoiding a specified incidence still exists if it existed initially, by replacing its portions inside F by walks in the forest and then taking a path. Discard other exterior vertices. Give each star edge value \(w_i/2\) and each exterior edge value \(-1\). Every simple cycle has **negative** total. To verify this, replace each visited star by just one route at its two indicated labels, keeping the true exterior edges. No index occurs twice. Even if the resulting routes revisit labels, [the private-run decomposition](label_forest.md#3-from-an-incidence-cycle-to-one-true-cycle) applies. Any nonnegative sum would give a simple physical cycle with a nonnegative interval excess. So the indicated cost test holds in the auxiliary graph before any lifting.

Choose a uniformly random binary even edge set on that graph. Each cyclic edge belongs with probability one half by toggling a cycle through it, and no bridge is included. Any nonempty even edge set has negative total by decomposition into simple cycles. Taking expectations gives (1), since the number of cyclic exterior edges is at most the size of the chosen forest. Only individual simple circuits were used for the physical test.

## 2. Which contacts are charged in a weak-side partition

Let G be 2-connected, \(Z_i\) pairwise disjoint nonadjacent connected open sets. Take all their incidences and F the full complement. Then
\[
                         C_i=\{x\in L_i:N_G(x)\not\subseteq Z_i\}.
\]
In fact a label with neighbors only in \(Z_i\) is a leaf of J. Otherwise take an outside neighbor, and from it in \(G-x\) go to the first hit of \(Z_i\). Prefix with the edge from x. Its passage to the last label y before that hit projects to a walk avoiding i, so the incidence \(ix\) belongs to a circuit. This uses 2-connectivity of the original G alone. Thus only **entirely private** labels can be missed. At an ordinary cutvertex apply the construction within either actual lobe.

For example take a partition of G into a deletion T and connected components off T. Apply (1) to the components passing the fixed-ratio test or any other stated sufficient condition. Put all remaining components, as well as T, in F. For each remaining component A let \(s_A\) be the least cost of a connected subgraph on A and its actual neighboring labels, using only edges touching A, spanning those labels. Use zero for no more than one label. Keeping such a subgraph per remaining component and a spanning forest of \(G[T]\) preserves every label connection. Thus a necessary condition when any incidence is charged is
\[
              \boxed{\displaystyle
         \sum_{\rm tested} |C_i| w_i
                 < 2(|T|-1)+2\sum_{\rm remaining} s_A.}         \tag{2}
\]
We require nonempty T here. The saving over a volume term for a very large receiver can be substantial. In particular at exactly two external labels \(s_A\) is just its shortest proper price. Moreover for any spanning tree on the exterior labels with edge weights their true proper distances through A, \(s_A\) is no larger than its weight. Select the actual linking paths and take their union. Intersections among these paths are allowed because the forest is selected **before** doing a circuit test.

## 3. A global bound in terms of the number of cyclic incidences

In the setting of §2 use \(n=|G|\le 2N\), z original sites below degree three in G. Let
\[
                    l=\sum_i |C_i|>0.
\]
The [connected representative theorem](expander_quotient_support.md#1-the-support-bound), with the [guarded path input](radial_uniform_all.md#1-statement-and-order-convention), gives
\[
          \boxed{\displaystyle
          \sum_i |C_i|w_i\ \ll\
                         z+n^{1/q}\{l\ln(2+n/l)\}^{1-1/q},
                 \qquad q=1+1/(1-\delta)>2.}                  \tag{3}
\]
At the two true 2-connected minima use \(z\le1\). With the trivial path bound one may instead use \(q=2\) under the remaining support inputs. The power saving in (3) comes from the representative theorem, not from the local signed interval argument.

Project the binary cycle space of G onto the parities on the l incidences. For an incidence \(ix\) use the total parity on all physical edges from x into \(Z_i\). Each of these coordinates is nonzero as a functional. Indeed x has another edge toward the outside of \(Z_i\), so use a simple cycle in G through the two edges by connectivity off x. The other incidence coordinates at the private leaves vanish. For every even set, retaining the true exterior edges and restoring the incidence parities gives an even edge set of J, by summing parity in each \(Z_i\). No interior path or cycle is being lifted at this step.

Select a smallest connected representative for the **image** of this map, of rank \(1\le j\le l\). Let m count its cyclic edges. By the cited support bound
\[
                      m\ll z+n^{1/q}\{j\ln(2+n/j)\}^{1-1/q}.
\]
Sample a uniform binary even set of this representative. Its projection uses each of the l incidence edges with probability one half since each coordinate is still nonzero. Its retained exterior edges each cost one, and their expected number is at most \(m/2\).
The uniform projection therefore has expected value at least
\[
                           \tfrac14\sum_i |C_i|w_i-m/2.
\]
It is nonempty with positive probability and has negative value whenever nonempty by §1. This proves (3), since \(x\ln(2+n/x)\) is increasing. The exterior traversals of the representative only pay for logical cycles. They need not be used in a single lift, or form a forest.

The bound holds anew on **every** sublist, taking the previously tested interiors outside the new list as available exterior vertices. Since the membership of \(C_i\) in §2 is intrinsic, this preserves each listed charge. Consequently at \(z\le1\)
\[
        \sum_{w_i\ge t}|C_i|
                   \ll n\,t^{-q}\ln^{q-1}(2t)
                                     \qquad (t\ge 1).           \tag{4}
\]
For a nonempty sum l in this test, we have \(lt\ll 1+n^{1/q}(l\ln(2+n/l))^{1-1/q}\). The 1 is absorbed since \(l\ge1\). If \(l<n/t^q\) we are done directly. Otherwise \(\ln(2+n/l)=O(\ln(2t))\) and raising the inequality to power q proves (4). In particular for any fixed \(0<s<q\)
\[
                   \sum_i |C_i|w_i^s=O_s(n).
\]
For the weights below one use the physical linear edge bound. The same summation follows at either true 2-connected minimum directly by 2-degeneracy after deleting a vertex of degree at most three.

For example, when \(l\to\infty\) at a minimum, write \(t=n/l\). A positive fraction of these incidences at weight at least \(t^a\) is impossible as \(t\to\infty\) for **every** \(a>1/q\), in particular at \(a=1/2\). This scale is set by the average available physical order per actual cyclic incidence. It puts no ceiling on the number of contacts with small or negative signed value.

[The projection and lift tests](exterior_check.py) verify 2,954 projected cycle spaces, 8,860 cyclic-incidence checks and 2,301 price averages. There are 5,392 fixed intermediate label visits on sample [incidence routes](label_forest.md), including 43,431 restored simple-circuit lengths. The [receipt](exterior_check.txt) uses synthetic values to check the proof interface, without testing dyadic avoidance or terminal pricing on the fixtures.
