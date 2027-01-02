# Repeatedly restoring all the contacts of one small 2-connected subgraph

2 January 2027 UTC. This is a physical consequence of the [inherited short covers](expander_inherited_cover.md). It provides a different test for an expansion lower bound. One can fill **every current contact at once** by disjoint open paths at a cost that stays sublinear through a growing number of rounds. Each residual component then needs a different bivalent in the most recent layer. To remain attached at an earlier physical vertex it must repeatedly spend actual incidences there.

## 1. Setting and the degree condition

Take X a genuine 2-connected physical order minimum, ordinary or one-defect. At a cutvertex take a true minimum lobe. Write \(r_y=3\) for the required degree at a site y, except \(r_y=2\) at a possible original defect. The following consequence of minimality is used:
\[
 \text{every nonempty proper induced subgraph has some site y of
                    degree below }r_y.                          \tag{1}
\]
In the one-defect case retaining a bivalent at the designated vertex is allowed. We use no minimum-order property of an induced subgraph on its own.

Take K an induced 2-connected block of order \(v\le2N\) with a set Y of b marked sites, covering all missing X incidences and any original defect present. Suppose
\[
      2\le b\le v^{1-a},\qquad 1/2<a<1,
\]
and every edge meeting \(K-Y\) belongs to a simple path of length at most R between different Y sites, with interior off Y. These are precisely the properties available on [every retained child](expander_inherited_cover.md#4-one-heritage-step-at-every-scale) at \(a=1-1/(2+\eta)\), with \(R=\lceil m^{1/2-\delta/16}\rceil\) for its own parent order m. Use the [guarded path estimate](radial_uniform_all.md#1-statement-and-order-convention) with exponent \(\delta>0\) and [the terminal partition](terminal_partition.md#1-the-estimate) at \(\beta=1-a\). A weaker a above \(1/2\) works as well by increasing the partition bound.

For any induced 2-connected \(A\subseteq K\) containing Y, let U be a component of \(K-A\). It contains no mark, so its X exterior is entirely in A. By (1), deleting U from **X** leaves some \(y\in A\) of degree below \(r_y\). Since \(d_A(y)\ge2\), necessarily
\[
             d_A(y)=2,\qquad r_y=3,\qquad
               \varnothing\ne N_X(y)-V(A)\subseteq U.           \tag{2}
\]
Such a y cannot serve two different U. In particular the number of components is at most the number of bivalents of A, even when the exterior degrees are unbounded.

## 2. A density bound for arbitrary minors of this block

For any simple minor J of K with s vertices one has
\[
                \boxed{|E(J)|\ll v^{1-\theta}s^\theta,\qquad
                             \theta=\frac{2a-1}{a}>0.}          \tag{3}
\]
A short derivation using **actual** terminal marks is useful here. For any subgraph on \(l\le s\) surviving branch sets and integer \(1\le h\le l\), apply the [terminal partition](terminal_partition.md#1-the-estimate) to one terminal per branch set. Mark the low sites of K. Branch sets meeting a low site can be deleted. The number of such sites is at most \(v^{1-a}\). With \(\epsilon<a\) there, the deletion and summed group boundaries in the minor cost at most
\[
                            C v^{1-a}(l/h)^a .
\]
This follows by deleting the branch sets meeting the physical separator. Each surviving set lies in one group. A deleted set adjacent to a surviving group must meet its actual exterior, using disjointness of the branch sets, as in [the minor proof](terminal_partition.md#3-a-complete-stage-with-no-bound-on-degree). If there are no more than h selected terminals it suffices to drop the branch sets at the low sites and keep one group.

Take \(h=\lceil C_1 (v/l)^{(1-a)/a}\rceil\) for a sufficiently large fixed constant. If \(h\ge l\) the trivial bound \(l^2\) suffices. Otherwise both the deletion and the total boundary count are at most \(l/2\). Charge every edge meeting a surviving group to this stage, at most \(h(l+\sum |\partial I|)\) in all by simplicity. The subgraph on deleted sites has at most \(l/2\) vertices and admits the same argument. Summing the geometric bound on \(lh=O(v^{1-\theta}l^\theta)\) gives (3). This inference would fail at the endpoint \(a=1/2\) without another saving.

For \(s=|A|\), form the simple incidence graph of all \(U\subseteq K-A\) against all sites of A, one edge per **distinct** contact. It is a minor by contracting the disjoint connected open sets U. By (2) its order is at most \(2s\). Thus the **total number of distinct contacts charged separately in each U** is \(O(v^{1-\theta}s^\theta)\).

## 3. One round of short ears

Fix **any** induced 2-connected A as above. For every pair \((U,y)\) where U is a component off A and y is one of its contacts, choose an edge from y into U. It lies on a short Y passage. Follow it from y up to the next A site. The open portion is in U, the new end differs from y, and the cost is at most R.

Begin with A. Process these requests in any order, always truncating the indicated path at its first subsequent vertex in the **current** enlarged graph. Add that portion and take the induced graph on the resulting sites. A step of length one may add no site. Every longer step is a genuine ear with two distinct ends on a 2-connected graph. This preserves 2-connectivity. Its open sites are new, so the nonempty open portions of all ears chosen in this round are vertex-disjoint. Moreover for each different pair \((U,y)\) the specified neighbor has been included, even if a prior step already included it.

Denote the final graph by \(A^+\). For \(y\in A\) write \(k_A(y)\) for the number of different components of \(K-A\) adjacent to y. Then
\[
 \begin{split}
         d_{A^+}(y)&\ge d_A(y)+k_A(y),\\
         |A^+|&\ll v^{1-\delta\theta}|A|^{\delta\theta}.        \tag{4}
 \end{split}
\]
The first comparison is for the actual vertices and actual edges. For the second, the number of open paths is \(O(v^{1-\theta}|A|^\theta)\) by §2. This upper estimate dominates b and one. Apply the uniform path inequality in K to this single family, allowing singletons, and add \(|A|\). This is where disjointness of the **open** portions matters. The degree of a common endpoint does not multiply the number of paths.

All original sites y of A now satisfy \(d_{A^+}(y)\ge\min(3,d_K(y))\). Consequently a witness y of (2) for any component still outside \(A^+\) must belong to \(A^+-A\). Such a y is interior to a particular ear of length at most R, so its two neighbors on that ear are exactly its neighbors in the induced \(A^+\). All other X neighbors of y are in the one component for which it is a witness.

## 4. Growing depth and private chains

For any fixed Y as above take \(A_0\) to be induced on a 2-connected subgraph containing Y, built from one cycle through two of its sites followed by one ear per still absent site. To add such a site take a fan to two different first hits on the current subgraph by 2-connectivity of K. The initial cycle opened at one edge and the open parts of the ears are disjoint paths in K. Thus
\[
                          |A_0|\ll v^{1-\delta}b^\delta
                                   \le v^{1-a\delta}.
\]
In the last inequality a fixed multiplicative constant is understood. More generally the same construction can require any additional specified \(O(v^{1-\xi})\) sites at fixed \(0<\xi<a\); then the final exponent in this starting estimate is \(1-\xi\delta\).

Iterate §3, writing \(A_{j+1}=A_j^+\). With \(q_0=\delta\theta\in(0,1)\), (4) gives
\[
                   |A_j|/v\le C_0 v^{-a\delta q_0^j}
\]
for an absolute \(C_0\) at the fixed inputs, since the geometric sum of the exponents on the leading constants is finite. Use \(\xi\) in place of a with additional specified sites. In particular for
\[
                  h=\left\lfloor
                       \frac{\ln\ln v}{2\ln(1/q_0)}\right\rfloor
\]
we have
\[
               |A_h|/v\le C_0\exp(-a\delta\sqrt{\ln v}).        \tag{5}
\]
All these statements are uniform in every choice of the original edges, paths, orders of processing and first ears.

For every \(x\in K-A_h\) there are genuine nested components
\(U_0\supseteq U_1\supseteq\cdots\supseteq U_h\)
containing it, one off each \(A_j\). For \(j\ge1\) the mandatory site of (2) for \(U_j\) lies in \(A_j-A_{j-1}\), in \(U_{j-1}\). Thus the witnesses at successive levels are distinct. The number of different \(U_j\) inside any one \(U_{j-1}\) is at most the number of bivalents on the new open ears there. This counts all children with no multiplicity at a surviving contact. For any earlier site y,
\[
          d_{A_j}(y)-d_{A_i}(y)
                    \ge\sum_{l=i}^{j-1} k_{A_l}(y)
                     \qquad(y\in A_i,\ i<j).                   \tag{6}
\]
In particular if y still has a neighbor off \(A_j\) in K, then its true degree is at least \(j-i+3\). Any additional adjacent child components only increase this bill. This is an explicit cost for retaining a hub, rather than counting the repeated visits to it as new vertices.

## 5. An additional budget on high incidences

One can require more than (6). At every step prescribe any further list of at most \(v^{1-\theta}|A|^\theta\) edges meeting the exterior of A in K. For an edge with both endpoints outside A, take its proper Y passage and its segment at consecutive A contacts containing the edge. Such a segment exists since \(Y\subseteq A\). Split at the current enlarged site set during processing and take the segment containing the edge, doing nothing if the edge is already retained. This adds at most one more open path per requested edge. The same proof of (4) and (5) goes through after changing the fixed constants.

Here are two useful simultaneous applications. Split this extra budget in two. At the initial round spend one half on all B incidences up to the indicated threshold, taking \(B=Y\). At every round spend the other half uniformly on A. Write \(s=|A|\). This ensures:

* Any old y with a neighbor still outside after the step had at least \(\lfloor(v/s)^{1-\theta}/2\rfloor\) **different** neighbors restored in the step. In particular a surviving old contact after any step up to h has degree at least \(\exp(c\sqrt{\ln v})\) for fixed \(c>0\), by (5).
* A site of Y still seeing the exterior in K after the first step has degree at least \(\lfloor (v/b)^{1-\theta}/2\rfloor\). In fact the budget there allows \(\lfloor v^{1-\theta}|A_0|^\theta/(2b)\rfloor\). Both count the actual neighbor sites, even if they belong to a single component.
* Instead of the first allocation to Y one may demand **all** incidences at its members up to \(v^{a-\epsilon}\), for any fixed \(\epsilon>0\). This costs at most \(v^{1-\epsilon}\) extra paths initially, hence \(|A_1|/v\ll v^{-\delta\min(a\delta\theta,\epsilon)}\). Iterate (4) from there. The bound (5) remains valid with a smaller positive coefficient in the exponential. In particular one can set a threshold \(v^{1/2+\epsilon'}\) for any \(0<\epsilon'<a-1/2\). Here the degree demand concerns K-neighbors. Missing X incidences at marks have never been presumed present.

In these rules the threshold at a vertex means to include all its currently unretained K edges when there are at most that many, and otherwise to take exactly that many. The assigned neighbor sites can be selected in any desired way. Higher incidence to the same site from the preceding mandatory contact list can only decrease the need for new paths.

For example in a bounded-degree host every K site at distance at most h from \(A_0\) is in \(A_h\) once v is large. Without a bound on degrees, a path from \(A_0\) to the exterior of \(A_h\) in at most h steps must pass through a site of degree at least \(\exp(c\sqrt{\ln v})\), before its last step. Thus the rising order of the processed graph alone does not certify expansion, and an obstruction concentrated at a persistent contact has to account for its repeated edge cost.

## 6. A shorter way of paying for all contacts

With the [connected quotient bound](expander_quotient_support.md) one can improve (4) using **all different labels of each component**, still at the same individual price cap R. Write
\[
                q=1+1/(1-\delta),\qquad b_0=1-1/q .
\]
If l is the total number of contact pairs \((U,y)\) at this step, then it is possible to choose the ears paying
\[
             |A^+|-|A|\ll b+v^{1/q}
                                   \{l\ln(2+v/l)\}^{b_0}.       \tag{7}
\]
When \(l=0\) no addition is required. In particular for any fixed \(\theta'<\theta b_0\), positive, the whole-size bound in (4) becomes \(O(v^{1-\theta'}s^{\theta'})\). This gain is for choosing the contacts economically. It does not assert that every required neighbor is inexpensive.

Use [the interior representative theorem](radial_label_rank.md#1-prescribed-physical-connections-inside-each-component) in K with the disjoint components U and all their actual contacts. For each U the exterior connects all its contacts by the connected A itself. Thus the theorem supplies physical forests joining all of each component's labels through it, with cost summed over U bounded by the right side of (7). For completeness the binary map records parity on the list of edges at y into U for each pair. At two distinct contacts take an interior path through U and a simple outside connection in A. Their cycle gives the indicator on these two labels in this component. Restrict a preimage in a common minimum representative to this region. Its only odd sites there are those two labels. A path in that restriction suffices, allowing intermediate labels. Thus the cyclic edges of the representative give all the required internal connections. The subgraphs at different components have disjoint edge sets, and a spanning forest in each retains these connections. The cost follows because the rank is at most l and K has at most b low sites.

In each resulting tree take its doubled walk, record the distinct labels at their first occurrences in cyclic order, and shorten each successive portion to the tree path between its ends. Total length is at most twice the tree size in edges. Starting from each label, stop its path at the **first different label**. This gives one proper passage per contact, with total price still within that bound. For each passage exceeding R, substitute any shorter passage through U from that label supplied by §3. Its other end is allowed to change. We have genuine separate paths of length at most R and total cost as in (7). Process them as in §3 to obtain the stated enlargement. Substituting (3) in (7) gives the exponent assertion, absorbing the logarithm by the slack in \(\theta'\).

One may retain the stronger power and demand many more particular edges in the same construction, at a lower additional budget. Indeed at most \(B\) extra edges chosen as in §5 add at most \(O(v^{1-\delta}(b+B)^\delta)\) new sites by the disjoint open-path argument. For example when \(\theta'<\delta\), a budget \(B\le v(s/v)^{\theta'/\delta}\) fits the new bound provided \(b\le v(s/v)^{\theta'/\delta}\), which follows from \(b\le s\le v\). All thresholds for this option are fixed before the iteration.

## 7. Capping every return price, not just the witnesses

A refinement useful for repeated visits is possible beyond the lower block's original short-cover threshold. Choose any fixed \(\psi\in(0,a)\) and let \(D=\lfloor v^\psi\rfloor\). In taking \(A_0\) one may ensure that **every** component off \(A_j\) has longest simple path of fewer than D edges for every j. Thus all the proper passages from a layer through any one open component, even unselected alternatives or those between nonconsecutive contacts, have price at most \(D+1\). This is a statement about open returns with no other layer visit. No bound on a path making many layer visits follows from it.

Indeed take a maximal family of vertex-disjoint D-edge paths in K. By [the uniform path bound](radial_uniform_all.md#1-statement-and-order-convention) its size l satisfies
\[
                      lD\ll v^{1-\delta}(1+b+l)^\delta,
                \qquad l=O(1+b+v/D^p),\quad p=1/(1-\delta).
\]
Their total order is \(O(v^{1-\sigma})\) with
\(\sigma=\min(a-\psi,(p-1)\psi)>0\). Include all their sites at the start by the extra-site variant of §4, for example at \(\xi=\sigma/2\). Any longer surviving path would supply a disjoint D-edge path contrary to maximality. The bound on the return prices follows by counting the two edges to the layer. One can use \(\min(R,D+1)\) in each actual selection in §3, and \(D+1\) for the **whole** proper menu.

There is a useful summable version. In the [nested induced hierarchy](expander_inherited_cover.md#4-one-heritage-step-at-every-scale) make the construction separately on every retained child K. One may include all its [short reference paths](expander_inherited_cover.md#5-one-global-set-of-short-paths-through-the-hierarchy) also in \(A_0\). Their order in this individual child is
\[
                    O(bR)\ll v m^{-(\nu-1/2+\delta/16)}
                             \le v^{1-(\nu-1/2+\delta/16)} ,
\]
using that child's own parent order m. Use the smaller \(\xi\) if needed. For \(h(v)=\lfloor\ln\ln v/(2\ln(1/q_0))\rfloor\) as in §4, the family of all final cores \(A_{h(v)}\) has summed order
\[
                  O\left(n\exp(-c\sqrt{\ln M})\right)           \tag{8}
\]
through the first child of order below M. In a parent band \(l\le m<2l\), the child order sum is \(O(n)\) by the incomparable-parent count and the single-step bound of [the nested selection](nested_lower.md#3-all-levels-of-the-loss-estimate). Use \(v\ge l^\mu\) in (5) and sum \(\exp(-c_0\sqrt{\ln(2^j M)})\) over \(j\ge0\), reducing the constant c in (8). The high-incidence option of §5 can still be used, with a fixed positive exponent loss at the first round. This summation does not insert the larger cores as new marks for the next refinement. Their order is paid only in excluding a set of root sites.

Thus apart from the vertices charged in (8) and the earlier exceptional hierarchy sites, every original vertex has the private bivalent and contact-layer conditions of §§3–5 at every one of its retained levels. One of its earlier short paths in §4 of the inherited cover still projects to a proper return at each new layer by splitting at consecutive visits. All other proper alternatives in the remaining component now satisfy the new cap as well.

The [hub controls](expander_hub_checks.py) exercise 166 rounds of contact restoration and test 849 private bivalents in synthetic cubic graphs. [Receipt](expander_hub_checks.txt). This uses the proper-subgraph degree condition, with the trivial path cap of the graph order.
