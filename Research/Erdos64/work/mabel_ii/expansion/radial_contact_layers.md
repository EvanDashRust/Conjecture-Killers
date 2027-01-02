# Short physical extensions preserving arbitrarily specified contact edges

2 January 2027 UTC. In [the return layers](expander_return_layers.md) one can keep every incidence selected in a round, including many at a high-degree site, and preserve genuine 2-connectivity. The order cost has exponent **strictly above one half** on the selected count together with the previous order. No short-cover assumption enters this estimate. There is a second bound retaining just one incidence at each specified contact pair, at the larger quotient exponent and with no charge to the old order.

## 1. The two extension bounds

Let K be a simple 2-connected dyadic-free graph of order \(v\le2N\), with z actual vertices below degree three. Use the guarded path exponent \(0<\delta\le1/4\) and the [signed power estimate](signed_power.md#1-result) at the same exponent. Put
\[
       p=1/(1-\delta),\quad q=1+p,\quad
       \beta=\tfrac12+(\delta/4)^2/10^5,\qquad \beta_0=p/q>\beta .
\]
For any induced 2-connected A in K, put \(s=|A|\). Take t **specified actual edges** with one end in A and the other outside. There is an induced 2-connected extension \(A^+\subseteq K\) containing A and all those edges, with
\[
        \boxed{\quad |A^+-A|\ll
                  z+v^{1-\beta}(s+t)^\beta .\quad}                 \tag{1}
\]
There is no restriction on repetitions of either end at different edges.

Alternatively take h different pairs \((y,U)\) of a site in A and a component U off A to which it is adjacent. One can extend with **some** K incidence at every such pair inside an induced 2-connected graph of added order
\[
         \boxed{\displaystyle
            O\big(z+v^{1/q}\{h\ln(2+v/h)\}^{\beta_0}\big).}          \tag{2}
\]
For no pairs use no added sites. With no hypothesis on an incidence path cover, these conclusions provide no cap on the length of every individual ear. They improve the order and use actual edges of the host.

For (2) take the joint projection onto the parities of incidences between y and U at the indicated pairs. Each is nonzero because U has another contact in A by 2-connectivity, and A is connected. Use [a connected representative](expander_quotient_support.md#1-the-support-bound), with joint rank at most h. Its cyclic edges are bounded by (2). For each pair take a simple cycle there with the desired parity. At y it enters U by exactly one edge. Its portion in U until the next A visit is a proper ear with a different A end. Add the union of all these ears to A and induce on its vertices. Each ear separately makes a 2-connected graph with A. Their union remains 2-connected since deletion of any site leaves them connected with A still present. The added order is paid by the cyclic edges. This argument proves (2).

## 2. A physical forest joining the assigned inward feet

We prove (1) by the exchange of [signed Steiner trees](../../astra63/signed_steiner.md) with the deletion input of [the robust support bound](robust_rank.md#1-supporting-any-quotient). Assume \(1\le t\le v\), since the larger case is immediate using K.

In each used U keep the specified edges there. If they have only one A end, add one more incidence to a different A end by 2-connectivity. The total number of chosen incidences is at most \(2t\). In U take a minimum-edge tree \(T_U\) containing all the chosen inward feet. A singleton is allowed. Every leaf of a nonsingleton tree is such a foot. In the union with A and the chosen edges, the added vertices preserve 2-connectivity.

* After deleting a vertex of A the tree still has at least one attachment to the surviving connected A.
* On deleting a tree vertex, each nonempty remaining tree component contains an old leaf, hence an incidence to A. In the singleton case the whole deleted tree is empty.

Thus the union, and its induced closure, are 2-connected. It suffices to bound the **sum of the actual tree lengths**. Let T be their forest. For the length calculation use just a fixed spanning tree of A, the chosen contact edges and T. Every edge of T lies on a circuit, since its two sides have contacts to A and those can join inside A, with the trivial connector allowed when the labels agree. Even a common hub thus leaves all tree-edge costs available to the final average.

## 3. Isolating the long parts off A

Split T into segments at all chosen feet and at all sites of tree degree other than two. There are at most \(4t\) segments, by the count of leaves and branch vertices. Empty trees need no segments. In \(K-A\) any simple path between different T sites otherwise off T, using no tree edge, costs at least the length of **each** whole portion of the connecting tree path obtained by cutting at the contacts and all segment ends. Indeed both contacts are in the same selected tree, since we used one tree per original U. Adding the path and removing any such portion with its open sites preserves connectivity on the required feet. This proves the exchange inequality by minimality.

Put \(r=20+\lceil(v/t)^{1/q}\rceil\). For a segment of length \(l>8r\) let I be its interval of coordinates \([2r,l-2r]\), and J the interval \([3r,l-3r]\). Each departure from J back to T of length at most r in \(K-A\) must end on this same segment within its own price in coordinate displacement. Otherwise the exchange would pay at least \(3r\), or less than the length of the displaced subsegment, both impossible. The same-segment displacement bound in fact holds at every price.

For each J use its neighborhood through distance \(\lfloor r/2\rfloor\) off T in \(K-A\), with paths starting on J and using no further T site. Different segments have disjoint such neighborhoods since a meeting would give a forbidden short departure. Take a minimum vertex cut from J to the last layer in this neighborhood with terminal deletion allowed. Empty last layers need no cut. The associated Menger paths have at least \(\lfloor r/2\rfloor\) edges, and all these packings are disjoint in K. Thus the summed cut order is \(O(1+z+v/r^p)\) by the [uniform disjoint-path estimate](radial_uniform_all.md#1-statement-and-order-convention) in K. Indeed if the count exceeds \(1+z\), its product with r is bounded by a constant times \(v^{1-\delta}\) times the count to power \(\delta\).

Retain I, the off-tree sites reachable from surviving J before its cut, and their frontier sites on the cut, including cut neighbors of surviving J sites. Take the induced connected graph on these sites in \(K-A\), denoted \(F_I\). Other neighbors of a cut site need not be restored. Every included off-tree vertex strictly before the cut has all its \(K-A\) neighbors present, since a return to T hits I by the short-departure bound. The same argument applies if the last layer is empty. Every J site outside the cut also has its whole \(K-A\) star. Consequences are

* The \(F_I\) are disjoint, with \(F_I\cap T=I\). Every I-end path in \(F_I\) costs at least \(l-4r\) by splitting at its segment visits and using the displacement bound. The distance equals this value.
* In the union of these tests, restore all A sites with all K incidences from tested vertices to A. Leave out edges between different tests. **Before** deleting A in the resulting graph the number of low sites among all the \(F_I\) is \(O(1+z+tr+v/r^p)\) by counting the cuts and margins in addition to the original low sites. Each \(F_I\) becomes one component after the common deletion.

## 4. Signed length and the real closure

Write \(E_I\) for the best excess of a consecutive integer interval of true prices for the I ends inside \(F_I\). By [signed power](signed_power.md#1-result) on the last union, at an absolute \(c>0\),
\[
    \sum_I(c(l-4r)-E_I)_+
       \ll 1+z+tr+v/r^p+v^{1-\beta}(s+t)^\beta .
\]
Taking the order upper bound v is legitimate since the union is on original sites. Both \(tr\) and \(v/r^p\) are \(O(v^{1-\beta_0}t^{\beta_0})\), so the last term absorbs them. Each long segment keeps the two exterior portions at cost \(4r\) and offers the I interval between them. On a shorter segment use its one fixed price. Denote the resulting interval excess by \(E_f\) at a segment f of length \(l_f\). Then
\[
                 \sum_f(c l_f-E_f)_+
                           \ll z+v^{1-\beta}(s+t)^\beta .
\]
The additional costs \(O(r)\) per segment were absorbed as before.

In the closure of §2 suppress the segments to edges of these values. Give the chosen incidences and the old spanning-tree edges value \(-1\). Each simple circuit is negative by genuine lifting, since the selected interval supports are disjoint off the proper contacts and private from A and T off I. Uniform binary even-set averaging thus bounds \(\sum_f E_f\) from above by \(2t+s\), as every segment is cyclic. This gives
\[
                       \sum_U |E(T_U)|
                             \ll z+v^{1-\beta}(s+t)^\beta.
\]
Add the at most \(2t\) tree components to obtain (1). No insertion at a folded terminal or cap on the incidence count of a deleted vertex is being used.

## 5. Iteration with a mandatory new layer beyond log base two of log order

Suppose K is an induced block as in [the contact restoration input](expander_return_layers.md#1-setting-and-the-degree-condition) of an actual 2-connected order minimum X, with \(b\le v^{1-a}\) marks covering every missing X star and the possible original bivalent, \(0<a<1\). Include all the marks in the initial induced 2-connected \(A_0\). We can also include any given list of \(O(v^{1-a'})\) additional sites for fixed \(0<a'\le a\). The path argument of [the initial seed](expander_return_layers.md#4-growing-depth-and-private-chains) gives
\[
                          |A_0|/v\ll v^{-a'\delta}.
\]
Indeed start with a cycle through two specified sites, adding arbitrary sites to the list if necessary. Add the open parts of ordinary ears through each still missing site by two disjoint first approaches. These open paths and the initial cycle opened at one edge are disjoint, so apply the path theorem with at most \(O(v^{1-a'})\) paths and \(z\le b\). Take induced closures.

Fix \(0\le u<1\). At order \(s_j=|A_j|\) set
\[
           T_j=\left\lfloor(v/s_j)^u\right\rfloor,\qquad
                              \theta=\beta(1-u).
\]
For every old site choose \(T_j\) actual edges to the exterior in K, or all if fewer. Use (1), also allowing an additional arbitrary list of \(O(v^u s_j^{1-u})\) edges from \(A_j\) to its exterior. Then, with \(x_j=s_j/v\),
\[
                       x_{j+1}\le C(x_j^\theta+v^{-a}).
\]
The starts, sites and old edge choices may all be selected separately in each achieved extension. In particular the process gives
\[
                   x_j\le C_0 v^{-a'\delta\,\theta^j},           \tag{3}
\]
by taking \(C_0\) large enough in terms of the coefficients and \(1-\theta\). The constants are independent of the number of steps.

Take now \(0<u<1-1/(2\beta)\), so \(\theta>1/2\). Fix
\[
      \frac1{\ln 2}<L<\frac1{\ln(1/\theta)},\qquad
      j_*=\lfloor L\ln\ln v\rfloor,\qquad
                     \omega=1-L\ln(1/\theta)>0.
\]
Thus even at a depth exceeding \(\log_2\ln v\) by a fixed factor, the final order is at most
\[
                     C_0 v\exp\big(-a'\delta(\ln v)^\omega\big).
\]
Any site of \(A_j\), \(j<j_*\), still seeing an exterior neighbor of \(A_{j+1}\) has had at least \(T_j\) true new neighbors added there, so has degree at least \(\exp(c(\ln v)^\omega)\) for some fixed \(c>0\). Consequently every path in K from \(A_0\) to \(K-A_{j_*}\) of length at most \(j_*\) must use such a high vertex before its last site. Indeed, starting on \(A_0\), take the first step where the reached vertex at step \(j+1\) is outside \(A_{j+1}\).

Every component U of \(K-A_j\) has, by [the ambient minimality test](expander_return_layers.md#1-setting-and-the-degree-condition), a private witness y of degree two in \(A_j\) whose entire X star outside \(A_j\) is nonempty and contained in U. We recall that X itself, rather than the current K, is the minimum. When U is deleted from X the remaining nonempty proper subgraph has some site below its required degree, three except possibly two at the original defect. Only a neighbor of U can lose an edge. All such neighbors are in \(A_j\) and have degree at least two there. This proves the assertion and makes the witnesses different across different U. Since each \(T_j\ge1\), all witnesses at depth \(j+1\) are new sites of \(A_{j+1}-A_j\). For each vertex still outside the final extension this gives distinct consecutive witnesses in its own nested chain of components, all on the new physical trees. Every witness is of degree two in its own layer's induced graph, even if it has large ambient degree.

## 6. Two other choices of requests

Using (2) instead of (1), restore some one incidence of every old site still seeing the exterior. One may take any \(\theta<\beta_0\) in (3), since \(x^{\beta_0}\ln^{\beta_0}(2+1/x)=O_\theta(x^\theta)\) on \(0<x\le1\). This keeps the witness conclusions at an even greater permitted depth, but the individual edges are no longer prescribed.

For saturation of **all** distinct component-site requests use also [the terminal partition minor estimate](expander_return_layers.md#2-a-density-bound-for-arbitrary-minors-of-this-block) at \(a>1/2\) there, writing \(\psi=(2a-1)/a>0\). The contact count is \(O(v^{1-\psi}s_j^\psi)\). Thus (1) with one prescribed actual edge at each pair gives (3) at \(\theta=\beta\psi\), or (2) with free edges gives any \(\theta<\beta_0\psi\). At every such step
\[
        d_{A_{j+1}}(y)\ge d_{A_j}(y)
           + \#\{U:U\text{ a component off }A_j\text{ adjacent to }y\}.
\]
This count may be much larger than a constant quota at a single site. The depth parameters here are specific to the chosen list of obligations.

These estimates constrain accumulated exposure and actual ambient degrees. Unlike the cover-based construction, they need no common upper bound R on costs of individual paths. They do not, on their own, give a lower bound on internal vertex expansion.

[Finite controls](radial_contact_check.py) and [receipt](radial_contact_check.txt) verify 673 prescribed contacts, 4,272 auxiliary deletion connections, 150 cyclic metric repairs, 3,872 lifted ears in 1,114 enlarged seeds and 320 actual two-edge augmentations. Run `python -B radial_contact_check.py` with NetworkX. The synthetic tests check the graph operations independently of the signed and order hypotheses.
