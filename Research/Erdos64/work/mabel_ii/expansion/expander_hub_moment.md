# A superquadratic moment for detours past the individual vertices

2 January 2027 UTC. Short generators need not include one cycle containing both specified edges of a turn. We measure the cost of that **particular** turn, without a degree bound. A long worst turn gives many separate neighbors at that vertex. Approaches to other such vertices project to a graph of large girth, while all remaining neighbors pay for disjoint regions in which returning through the very same vertex is forbidden at a dyadic price.

## 1. The result

Use X simple, 2-connected and dyadic-free, of order \(n\le2N\) with at most one site below degree three, and the strict numerical comparison below N. It can be either 2-connected minimum or an actual minimum lobe. Use the [full-star partition](expander_partition.md#1-partition-statement), the [uniform path exponent](radial_uniform_all.md#1-statement-and-order-convention) at \(0<\delta\le1/4\), the [signed estimate after deletion](signed_power.md#1-result) and the [one-restart price argument](ear_power.md#4-next-exponents) with local logs. Write
\[
    \beta=\tfrac12+(\delta/4)^2/10^5,\qquad
    q_*=\frac1{1-\beta}>2,\qquad p=\frac1{1-\delta}.
\]
In particular \(q_*<1+p\). The price exponent needed below is any fixed \(Q>1+q_*\) in the stated range of the one-restart argument. No iteration to unbounded exponents is needed here.

For a real vertex y set
\[
    T(y)=\max_{x,w\in N_X(y)}
                           d_{X-y}(x,w).
\]
This uses a different deletion at each vertex. It is defined by 2-connectivity. At distinct x,w the minimum length of a simple cycle containing both \(xy,yw\) is exactly \(2+d_{X-y}(x,w)\). Then for all integers \(R\ge2\)
\[
        \boxed{\displaystyle
       |\{y:T(y)>R\}|\ll n\left(\frac{\ln(2R)}R\right)^{q_*},
               \qquad
       \sum_y T(y)^s\ll_s n\quad(0<s<q_*).}                     \tag{1}
\]
Thus even the **worst two prescribed incidences** at each site have a uniformly bounded second moment. The claims do not draw a cycle using turns at several vertices simultaneously.

## 2. The short-turn classes

Take R sufficiently large since smaller fixed R are immediate. Use the following integer scales:
\[
  a=\lfloor R/400\rfloor,\quad g=32\lceil\log_2(2R)\rceil,\quad
  b=\lfloor a/(8g)\rfloor,\quad r=\lfloor b/40\rfloor,\quad
                             t=\lfloor r/10\rfloor .
\]
In particular \((g+2)(b+1)<a\), \(10r<b\), and \(t\asymp r\asymp R/\ln(2R)\).

For each y form the graph on \(N_X(y)\) with two distinct neighbors joined when their distance in \(X-y\) is at most t. At a disconnected such graph the parity of the edges from y to one component is nonzero on the X cycle space, by 2-connectivity. It vanishes on all cycles of length at most t, since at y such a cycle joins two neighbors in the same component. In particular a representative surjecting onto the quotient by the t-short span must contain y among its **cyclic** vertices.

By [the rank iteration](quotient_iteration.md#3-back-to-short-span-codimension) at Q that quotient has dimension
\[
                  k\ll n t^{-Q}\ln^A(2t)
\]
if positive, absorbing the original \(O(\ln(2t)/t)\) term at sufficiently large t. A common representative then has at most
\[
                O(kt+1+n t^{1-Q}\ln^B(2t))                    \tag{2}
\]
cyclic edges. This is [the free-scale support argument](radial_thin_packing.md#4-length-of-the-common-support-at-a-freely-chosen-scale) at scale t. Its use here follows directly by omitting \(O(kt)\) edges around nodes, applying the aggregate interval estimate at exponent Q to the protected t-step intervals in two colors, then averaging over the binary cycle space. The earlier restriction there to \(Q<3\) in the local **ball count** is not used in the support argument. This also follows from [the interval coloring calculation](quotient_iteration.md#2-a-constant-coloring-and-independent-changes) at this free scale. When k is zero there are no such vertices. Otherwise the nonzero rank bound absorbs 1 into \(O(kt)\). Since \(Q-1>q_*\), the Q term absorbs all fixed log powers in (2) for an \(O(n t^{-q_*})\) bound. Discard all the disconnected cases.

Write H for the remaining vertices y with \(T(y)>R\). At every y in H choose **100 neighbors** pairwise at \(X-y\) distance greater than a. Indeed take a path in the connected short-turn graph from a neighbor x to one at distance above R. The distances from x change by at most t per step. At the first crossing of each of the thresholds \(2ja\), \(1\le j\le100\), the overshoot is at most t. These give the desired list. We call each selected incidence \((y,x)\) a record.

## 3. Approaches to other vertices of H

Call \((y,x)\) close if x can reach another site of H in \(X-y\) within b steps, allowing zero. Choose one such approach, ending at the first other H site, and prepend \(yx\). Thus the open part of this route avoids H.

For \(R^{12}<n\), use [the full-star partition](expander_partition.md#1-partition-statement) through size \(R^{12}\), with separator Z, disjoint groups \(I_j\), and **actual neighbors** \(A_j\subseteq Z\). It gives
\[
                         |Z|+\sum_j |A_j|\ll nR^{-4}\ln(2R).   \tag{3}
\]
The term from the single low site is at most \(O((n/R^{12})^{1/6})\). For \(R^{12}\ge n\) take the entire graph as one group and \(Z=\varnothing\). Set aside all close records at \(y\in Z\), costing at most \(100|Z|\).

For a group \(I_j\) form a directed graph on
\[
                              (H\cap I_j)\cup A_j .
\]
For every close record at a site y of that group use its chosen route, truncating at its first visit to Z if necessary. It ends at a different site in the displayed list and avoids every other site of the list internally. Put a directed edge to that site from y. Two edges cannot have the same ordered ends: their approaches would give a path off y between two of its chosen neighbors of length at most \(2b\), violating their separation. Both directions of an edge are allowed.

Partition the displayed vertices into two classes at random and keep only edges directed from the first to the second. The resulting simple bipartite graph has girth greater than g. At a shorter cycle take one source y. The two chosen neighbors of y on the corresponding approaches would be connected **off y** at cost at most \((g+2)(b+1)<a\). Indeed follow the two tails and the intervening cycle edges using their real routes. No other route uses y internally. Overlaps can only require shortening a walk. This is a distance test, with no claim that a projected circuit lifts simply.

A simple graph on at most \(R^{12}\) sites and girth above g is 2-degenerate. Otherwise breadth-first growth in a minimum-degree-three subgraph through \(\lfloor (g-1)/2\rfloor\) levels exceeds \(R^{12}\). There are at most twice as many retained edges as sites. Each directed edge was retained with probability \(1/4\). Thus the number of close records at sites in the groups sums to at most \(8(|H|+\sum |A_j|)\). Including the ones set aside at Z, their total is at most
\[
                         8|H|+O(nR^{-4}\ln(2R)).
\]
Consequently either \(|H|=O(nR^{-4}\ln(2R))\), sufficient for (1), or at least \(50|H|\) remaining records are not close.

## 4. All other records pay in disjoint ordinary regions

Let m be the number of nonclose records and assume \(m\ge50|H|>0\). For each \((y,x)\) use the ball of radius \(10r\) about x **in \(X-y\)**. These balls are pairwise disjoint and miss H. At one owner y use the a-separation. With two different owners, a meeting would join x to the other owner by a walk of length at most \(20r+1\le b\) off y. Indeed the second ball excludes y just as the first excludes the other owner.

In the short-turn graph at y take a path from x to another selected neighbor. Choose the first site w of that path with \(d_{X-y}(x,w)\ge r\). Then
\[
                  r\le d_{X-y}(x,w)\le r+t,
                             \qquad x,w\in N_X(y).
\]
Fix a shortest such x,w path P off y. In \(X-y\) take the induced closed \(3r\)-neighborhood of P. All its sites lie in the indicated \(10r\)-ball. Use a minimum vertex cut D from P to its layer of sites at distance \(3r\), allowing deletion on both sides and taking an empty cut if the layer is empty. Menger supplies \(|D|\) vertex-disjoint paths there of length at least \(3r\). Over all records these are disjoint in X. The uniform path estimate therefore gives
\[
                         \sum |D|\ll 1+n/r^p .                 \tag{4}
\]
Retain P, D and all sites reachable from surviving P sites after deleting D in this neighborhood. Take the induced graph off y on these retained vertices, keeping its component containing P. Every included site outside D has all its \(X-y\) incidences there, since it is reachable off D and cannot be on the outermost layer. Its neighbors in D are also in the retained component.

Use the disjoint union of these m ordinary graphs, restore H, and put in all actual edges from the retained ordinary sites to H. This is a subgraph of X, hence on at most n sites and dyadic-free. The only possible degree losses at the ordinary sites, **before deleting H**, are among the cuts, apart from the one originally low vertex. In the m components after deleting H the specified distances still equal the original \(X-y\) distances of x to w since P was retained. Every actual x,w path in that component closes by the two genuine edges to y. In particular its best integer interval has upper endpoint minus twice lower endpoint **below two**, since otherwise the translated interval would contain a power of two.

Apply [signed distance after deletion at arbitrary connectivity](signed_power.md#1-result), with the clipped proof there and the [guarded path input](radial_uniform_all.md#1-statement-and-order-convention). Since \(1+m+|H|\ll m\), we obtain for sufficiently large r
\[
              m r\ll 1+n/r^p+n^{1-\beta}m^\beta .
\]
The isolated term 1 is absorbed on the left. Thus either \(m\ll n/r^{1+p}\) or \(m\ll n/r^{q_*}\). Both are sufficient for (1). Summing the tail over dyadic R gives the claimed moments.

## 5. An arbitrary list of separated turns

Here is a useful uniform form. Take **any** set Y of actual vertices and, for each \(y\in Y\), any list \(F_y\subseteq N_X(y)\) mutually at distance greater than R in \(X-y\). Then
\[
             \boxed{\displaystyle
              \sum_{y\in Y}|F_y|
                  \ll |Y|+n\left(\frac{\ln(2R)}R\right)^{q_*}.}  \tag{5}
\]
No bound on repetitions of the same neighbor at different y is assumed.

Take the scales of §2. At every y with disconnected short-turn graph, each of its components has nonzero incidence parity in the same short-span quotient. The representative used in (2) must use an edge of that component at y, hence the **number of these components in total** is at most twice its number of cyclic edges. This costs \(O(n t^{-q_*})\). The connected cases have one component apiece. In each component containing only one listed neighbor pay that record directly by this bound and \(|Y|\). Every remaining record has another selected neighbor in its own component at distance above R.

Apply §3 to the remaining records, using Y in place of H, with this addition for the possibly numerous close records at sites of Z. If \(y\in Z\) and the chosen route begins with a step into \(I_j\), assign its directed edge to that same group starting at \(y\in A_j\) and truncating at the next Z or other Y hit. The high-girth proof is unchanged, since the interiors still miss all Y and Z sites. If the first step is instead to another member of Z, charge this edge directly. There are \(O(|Z|)\) such directed incidences by the [hereditary linear edge bound](radial_label_rank.md#1-prescribed-physical-connections-inside-each-component). Thus all close records cost \(O(|Y|+n R^{-4}\ln(2R))\).

If there are at most \(|Y|\) remaining nonclose records we are done. Otherwise use §4. The chosen second neighbor w is available by connectivity in the particular short-turn component of the original neighbor, and the inequality \(1+|Y|+m\ll m\) still holds. The disjointness, genuine cycle test and all costs are the same. This proves (5).

The [finite checks](expander_hub_checks.py) compare 1,578 prescribed turns to actual simple cycles, certify 373 nontrivial parity classes, and verify truncation and closing at 40 disjoint synthetic balls. [Receipt](expander_hub_checks.txt). These controls isolate the geometry from the large-order inputs.
