# A physical separator from short passages, without a degree bound on the name graph

2 January 2027 UTC. This complements [induced paths of closed cells](port_induced_width.md). An arbitrarily large clique created by one shared site is harmless for the present projection. We keep the real labels, not the clique of cells. We also allow an arbitrary number of components and cutvertices in each private interior. At every polynomial expansion bill, a compact physical support forces a fan at one high site, or a small common deletion exposes many disjoint long angles. The new costs are the order of a true subgraph made of short passages and a vertex cover of pairs which cannot be represented cheaply.

## 1. The finite construction

Let X be simple, H an induced subgraph of order \(m\ge2\), and \(K_i\) arbitrary subgraphs of H, union of vertex sets V. In each cell mark a set \(Y_i\) of sites including all intersections with other cells and all sites missing any X incidence. Put
\[
 Y=\bigcup_i Y_i,\quad M=\sum_i |Y_i|,\quad
          R=\max(1,\max_i |Y_i|),\qquad S=N_H(V)-V.
\]
Assume V covers at least \(3m/4\) and every cell has at most \(m/2\) sites. The rest of the construction applies without these size bounds for a weighted separator on V.

Take all components U of \(X[V-Y]\). Each lies privately in one cell and all its X neighbors outside U are in the labels \(Y_U\subseteq Y_i\) of that cell. Indeed each private site has its entire X star there. Use the simple incidence graph F of all U names and labels in Y, including also the actual edges within Y.

A required pair is an unordered pair of different labels a,b adjacent to a common U and lying with U in one nonbridge block of F. It is required only once even if many U witness it. Each witness gives an exterior connection in \(X-U\). A path from a to b in the block after deleting the name U lifts by connecting each successive pair of labels inside the visited component, which is never U.

Choose a length cap \(D\ge2\). Keep all edges within Y. For every required pair not so joined, keep one proper route through at most D edges if available in any witnessing U. A proper route starts and ends at the two labels and is otherwise wholly in U. Call a pair bad if neither kind of representation was possible. Let Z be any vertex cover of the graph of bad pairs **on the actual labels**. Write P for the subgraph consisting of all Y, their true edges and the chosen routes, and \(w(P)=1+\operatorname{tw}(P)\), using zero at empty P. This graph satisfies
\[
       |P|\le |Y|+D\sum_i \binom{|Y_i|}2\le (1+DR)M.                 \tag{1}
\]
Overlapping routes are allowed. There is no activation, parity or even dyadic assumption in this construction.

Let \(B_j\) denote the sum of the j largest cell mark counts, padded by zeros. In particular \(B_j\le jR\). Then
\[
 \boxed{\qquad
      \alpha(H)m/8
       \ \le\ |S|+|Z|+\max\{R,\,B_{w(P)}\}.
        \qquad}                                                   \tag{2}
\]
An empty list of labels with \(M=0\) is allowed. The coefficient R is independent of the number of cells containing any one site of Y and the number of its incident edges. The same proof works with any system of representatives for a subset of the required pairs, covering all missing pairs by Z and using its actual \(|P|\) in place of (1).

## 2. Bags of actual labels

Start with a width-optimal tree decomposition of P. Keep the label occurrences. Replace every interior site of a selected route by the union of the end labels of **all** selected routes using that site. For each label these new occurrences are connected to its old occurrences along the individual routes. Every represented pair has a common bag, by the interior substitution or its actual edge. Each old site costs a subset of the marks of a **single** cell, by privacy for an interior site, and by any one choice of cell for a label itself. Thus each bag costs at most \(B_{w(P)}\). Add Z to all bags, using a single bag if necessary. Every required pair now has a common bag, since all label sites occur.

For each nonbridge block Q of F take a separate copy of this decomposition restricted to the labels of Q. For every U in Q, the labels in \(Y_U\cap V(Q)\) form a clique of required pairs. Their occurrence subtrees have a common bag by pairwise intersection. For a bridge or isolated site use just the bag of its labels, covering an actual label-label edge if necessary. A bridge between two labels likewise costs at most \(B_{w(P)}\), since both are in P and their edge was retained.

For **each** U form one more bag consisting of all \(Y_U\), and for each label y form a bag \(\{y\}\). Attach each such bag once to the copy of each incident block, at a bag containing the corresponding clique or site. This is a forest since the incidence graph of blocks and sites is a forest. Join trees arbitrarily. Occurrences of each y are connected. In particular any occurrence at the bag of U is joined through the block of their incidence to the singleton bag of y. The maximum size is at most \(|Z|+\max\{R,B_{w(P)}\}\). This construction handles an articulation U connecting quite different classes of labels with **no** short interior route required between classes.

For arbitrary nonnegative weights on V allocate each label's weight to its own bag, and the total weight of each U to the bag of \(Y_U\). Delete the actual labels of a centroid bag and also S. An outside component cannot meet V. A surviving component in V either lies wholly in one U or sees a surviving label. In the latter case its surviving labels project to one branch since each label edge and each passage through a U has a common bag for its two labels. Every U it meets has its own mass bag in that branch as well, by the incidence to a surviving label. Thus its weight is at most half. With unit weights and the size bounds, all surviving components have order at most \(m/2\). Unless at least \(m/4\) sites were deleted one can take a union of components of size between \(m/4\) and \(m/2\), grouping smaller ones if necessary. The exterior of this union in H was removed. This proves (2) since always \(\alpha(H)\le2\) by testing a set of order \(\lfloor m/2\rfloor\).
## 3. A compact support or a fan at one site

Use a 2-connected simple dyadic-free ambient X of order \(n\le2N\) under strict numerical comparison, with at most one site low in X. Here P may be **any** subgraph of X, with arbitrary losses. Take
\[
                      0<\xi<1/4,\qquad a=1+\xi/100.
\]
Use the full hypotheses of [long paths from terminal support](radial_terminal_paths.md#1-result), including the arithmetic choices, [the bounded divisor wave](width_wave.md#3-a-bounded-private-change-cannot-be-reached), and subpower short generation in X. If \(w=w(P)\ge n^{c_0}\) for fixed \(c_0>0\), put \(h=\lfloor w/3\rfloor\). At \(|P|\le h^a\) the following **must** hold.

* A single true site y receives at least \(\Omega(h/\ln^4(2h))\) paths of subpower length from different sites in P. These paths are disjoint except at y, even including the alternatives. For any fixed k each has k independent unit changes in a bounded private network.
* At least \(\Omega(h/\ln^3(2h))\) disjoint true paths starting in P have length at least \(h^{1-\xi}/20\). The two claims need not use the same starts.

To see this, work in a block of P attaining width w, by gluing smaller block decompositions at cut sites otherwise. Take h [robust terminals](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals) in that block. The block itself meets [the terminal support requirements](expander_terminal_trials.md#1-input-and-working-domains). Its order and circumference are at most \(h^a\), smaller than \(h^{3/2-\xi}\). Its terminals lose at most j after any deletion of \(j\le h/10\) sites in the stated majority sense. Thus one can work there without adding any long paths to the support.

In the stabilizations of that test use X as ambient graph, so one original low site and the ambient short span suffice. A bounded divisor along a subsequence is excluded by the bounded divisor wave. This uses the fixed private test at just one k greater than that bound. The finite number of seed cycles is immaterial, since a single nonempty block grows for \(O(\ln(2n))\) rounds at the subpower generator scale, inside the allowed cost by polynomial h. No assumption \(p=O(h)\) is required once the divisor is bounded. At a divisor tending to infinity apply [the short activated fan](radial_terminal_fan.md#1-result-and-scales), taking one arm per indicated old link at the most frequent actual label, and separately the long-path result. The fan's starting positions lie in the tested block of P. The ambient generator bound gives its stated rank and price hypotheses at any polynomial h.

For comparison only, if \(0<\xi<\delta/4\) for an [all-scale path exponent](radial_uniform_all.md#1-statement-and-order-convention) \(\delta\le1/4\), then the long-path branch forces
\[
           n\gtrsim h^{1+(1-\xi)/(1-\delta)}/\ln^3(2h).
\]
Consequently one also has
\[
                  w(P)\ll_\xi 1+|P|^{1/a}+n^{1/(2+\delta/2)} .    \tag{3}
\]
This numerical comparison is redundant under [the stronger global width inputs](physical_terminal_growth.md#2-a-cheap-cut-gives-a-lower-witness). They already rule out that high ambient width. The transfer below uses the fan without any such threshold. The [bounded ratio theorem](width_wave.md#1-the-comparison-to-be-proved) alone gives \(w(P)=o(|P|)\) whenever \(|P|\ge n^c\) for a fixed \(c>0\). A bounded ratio of support order to its width would give the same contradiction directly in a width-attaining block.

## 4. A bound in actual low sites after removing the shared marks

Without choosing a cap one can represent **all** required pairs. For each pair not already an edge select one witnessing U, and let
\[
      z_*=\sum_{U\ \mathrm{selected}}
                              \#\{v\in U:\deg_U v<3\}
\]
with each selected component charged just once. No other U need be counted. Apply [the joint contact forest](radial_shared_prices.md#2-the-common-label-graph) on this list, using its short-generation and simultaneous damage inputs. For each pair prescribe one neighboring site in that U for each of its labels. The two requests belong to one class by the exterior connection, and there are at most \(2\sum_i\binom{|Y_i|}2\) requests counted over groups. Thus there is an actual support in the disjoint interiors joining all the groups, with
\[
                         O(z_*+M R n^{o(1)})
\]
edges. Adding the actual boundary incidences and all labels, we may select a simple route for each pair in this union. Their total support order has the same bound.

For independent degree-at-least-four sites one has an elementary version with \(O(s(z_*+M))\) sites, where s is the short generator bound. In each selected U count the sites touching Y. A site seeing a high label is low in U by degree independence, and the other labels together have at most \(3|Y|\) incidences. Thus the total is at most \(z_*+3M\). Use the [inside forests](expander_cell_wave.md#1-an-inside-forest-for-all-substitutions) in these U, including each touching site even if its tree is trivial. Every requested pair of feet lies in the same tree because of its exterior connection. Adding Y gives the claimed support. In particular the estimate does not need a restriction on the number of components incident with one cell or label.

If the support is small enough that \(M,z_*\le h^{1+o(1)}\) at \(h=\alpha(H)m\ge n^\beta\), fixed \(\beta>0\), \(R=n^{o(1)}\) and \(|S|\le h/32\), (2) forces \(w(P)\ge h^{1-o(1)}\), so §3 applies. These are **actual ordinary low sites after deletion**, counted without assuming that an omitted high label has a bounded number of incidences into one cell.

## 5. The fan or a simultaneous list of genuine angular turns

Here is one application without any bound at all on \(z_*\). For fixed \(\beta>0\), suppose a sequence of parents satisfies
\[
     h=\alpha(H)m\ge n^\beta,\qquad |S|\le h/32,\qquad
                       R\le n^{o(1)},\quad M\le h n^{o(1)} .
\]
For any fixed
\[
         0<\lambda<a-1,\qquad 0<\chi<1-\frac{1+\lambda}{a},
              \qquad D=\lfloor h^\lambda\rfloor ,
\]
one of the two alternatives below must hold. In one there is a compact physical support of order at most \(h^{1+\lambda+o(1)}\) carrying the fan of §3 with parameter \(\gtrsim h^{1-\chi}/R\). In the other a single deletion of \(O(h^{1-\chi})\) labels exposes \(\Omega(h/R)\) disjoint angular geodesics, each of length at least \(cD/R\). There is no upper bound on n relative to h except polynomial dependence.

### One block and its actual hanging pieces

For a block \(Q_0\) of F form a graph on its label sites by retaining their true edges and putting a clique on the labels of each U in that block. At least one such graph has bag size \(\gtrsim h\). Otherwise use the separate decompositions in §2, with each required clique already supplied, and the final bills would be bounded by \(|S|+\max(R,\max_{Q_0} w_{Q_0})\) in (2). Indeed this gives \(\max_{Q_0} w_{Q_0}\ge 3h/32\) for all sufficiently large n.

Use the full incidence graph \(F^*\) on Y and the components of \(X-Y\). It includes F. The additional components lie outside V, and no boundary cost for them will be imposed. Take a nonbridge block Q of \(F^*\) containing such a \(Q_0\). Put \(Y'=Y\cap V(Q)\). On \(Y'\) retain the true edges and the cliques on the sets
\[
            A_U=Y_U\cap Y'\qquad
                 (U\text{ from F with its name in Q}).
\]
Call this graph J. No clique at an additional component is required. We have \(w(J)\ge 3h/32\). The labels of each \(A_U\) are all neighbors of U in Q, since a block contains every edge between its vertices. Each has at most R labels.

For each such U add all hanging components at U, obtaining a connected physical open set \(U^+\). More precisely take the site U of \(F^*\) and every component of \(F^*-V(Q)\) attached to that site, and uncontract all names in this union, retaining its actual labels as ordinary sites. Any outside component attaches to just one Q site by maximality of the block. Thus the \(U^+\) are disjoint, and their exterior labels in X are exactly \(A_U\). Those labels lie together in a component of \(X-U^+\), by lifting paths in \(Q-U\). No order comparison on an enlarged set as a separate minimum is needed.
### A single small set and a large matching

Let \(J_D\) retain a J edge exactly when it is an original label edge or it has a proper passage through some witnessing \(U^+\) of cost through D. Represent one such passage per edge and form the analogous physical \(P'\) using \(Y'\). It still obeys (1), since each pair belongs to one original cell's marked list. The expansion of its decomposition gives
\[
                        w(J_D)\le R w(P').
\]
Every added interior site can be charged to the cell of its unique original U name, since all paths using that site stay in that one enlargement and have both labels in that original cell. If \(w(J_D)>h^{1-\chi}\), use the first alternative. Indeed \(w(P')>h^{1-\chi}/R\), and \(|P'|\le h^{1+\lambda+o(1)}\) by (1). For the parameter in §3 this gives \(|P'|\le \lfloor w(P')/3\rfloor^a\). In particular the number of short disjoint arms to one y is at least
\[
                           \Omega\left(\frac{h^{1-\chi}}{R\ln^4(2h)}\right).
\]

The fan center y lies in Y or outside V. Indeed every enlarged \(U^+\) contains at most \(D\binom R2\) sites of \(P'\). A center inside it can receive at most that many arms starting inside, and at most R more by the actual boundary. Other components of \(X[V-Y]\) have no sites of \(P'\), unless absorbed in one of those enlargements, and also have at most R contacts. If \(H=X\) and \(|S|=o(h^{1-\chi}/(R\ln^4(2h)))\), the center must even lie in \(Y\cup S\). Each arrival at y outside V visits V first, since any start outside V lies in an enlargement with boundary in \(Y'\) and y cannot belong to that same enlargement. If y were outside \(V\cup S\), the paths would need different sites of S.

Otherwise \(w(J_D)\le h^{1-\chi}\). Take \(t=\lfloor h/40\rfloor\) robust terminals in J by [the elementary width test](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). A centroid bag \(Z_0\subseteq Y'\) in this decomposition of \(J_D\), with the terminals as weights, has order \(O(h^{1-\chi})\). Give each component of \(J_D-Z_0\) a different color, so each has at most \(t/2\) terminals. The edges of J crossing colors have a matching of order \(\Omega(h)\). Indeed deleting both ends of a maximal matching together with \(Z_0\) would otherwise cost at most \(t/10\), yet every remaining J component would be monochromatic. This contradicts retention in J.

Each matched crossing has a witnessing \(U^+\) with the two endpoints among \(A_U\). Keep just one crossing per original cell, still \(\Omega(h/R)\) witnesses. All of them have different \(U^+\). At each of these sets choose the color of one endpoint as left, all other colors as right. **Every** proper left-to-right price through this enlargement exceeds D. Otherwise the two colors would be joined in \(J_D-Z_0\). In particular this restriction is valid on the enlarged open set even when it is much larger than the original component.
## 6. Two kinds of actual punctured geodesics

We continue with this list of \(\Omega(h/R)\) distinct witnesses, and \(s=n^{o(1)}\) a generator bound in X.

**One common puncture set.** Let L and B denote the sets of open neighbors of the left and right labels of \(A_U-Z_0\) in \(U^+\). Their intrinsic distance exceeds \(D-2\), by the preceding price test. There is a chain of open sites touching labels with consecutive \(U^+\)-distance at most s joining L to B. This follows from [the inside forest](expander_cell_wave.md#1-an-inside-forest-for-all-substitutions) because the labels are exterior-connected.

On this chain take the first site p at intrinsic distance at least \(D/2\) from L. Its distance from either L or B is at least \(D/2-s-2\). Continue on the chain until first distance at least \(D/8\) **from p**. All these sites are within \(D/8+s\) of p. They lie at distance at least \(3D/8-2s-2\) from both L and B, so each touches a label in \(A_U\cap Z_0\). For consecutive positive integer multiples of \(2s\) through \(D/8\), take the first crossing of that distance from p. These sites have distances from p separated by at least s. Some one label \(y\in A_U\cap Z_0\) thus has
\[
                      \gtrsim D/(sR)
\]
different neighbors among them.

Take the two of these neighbors with extreme distances from p. Their intrinsic distance is at least \(cD/R\) and at most \(D/4+2s\). A geodesic in \(U^+\) between them is still geodesic in \(X-Z_0\), and even in \(X-(Z_0\cap A_U)\). Reaching an exterior label that is not deleted requires first reaching L or B, farther away than this entire price. The path therefore stays in its own \(U^+\), and its ends are neighbors of the **same true y**.

In particular
\[
  \boxed{\qquad
       \sum_{y\in Z_0}\deg_X(y)\gtrsim \frac{hD}{s R^2},\qquad
       \max_{y\in Z_0}\deg_X(y)\gtrsim \frac{h^\chi D}{sR^2}.
          \qquad}                                                \tag{4}
\]
The same y must serve at least \(c h^\chi/R\) different witnesses for some absolute c on these inputs. There is no double charge of an ordinary neighbor at two different enlargements. If high sites are independent, almost all charged neighbors are themselves true cubic sites, and all are low after deleting \(Z_0\).

**Connected individual punctures.** All labels in \(A_U\) can be joined by a connected set \(T_U\subseteq U^+\cup A_U\) of order at most \(1+sR\), by [the cheap label graph](radial_shared_prices.md#2-the-common-label-graph) on this single open set. Indeed each pair belongs to one cheap class by exterior connectivity. Choose a tree of cheap pairs and take one true proper passage per tree edge.

Take any shortest proper transverse path through \(U^+\). It costs more than D. Its open part is geodesic intrinsically in \(U^+\), since any shorter connection there would shorten a path at the same pair. Split it at visits to \(T_U\), including the original two ends. The longest surviving subpath avoiding \(T_U\) has length \(\gtrsim D/(1+sR)\). Both its ends are adjacent to the connected \(T_U\). It is geodesic in \(X-T_U\), because all exits from \(U^+\) have been deleted. In particular these are disjoint actual geodesics, each polynomial in n and fitting the initial geometry of [the angle restart](angle_restart.md#1-statement-and-scales) on its further inputs. The \(T_U\) may share labels. Their interiors away from \(Y'\) are disjoint. No claim that restarted branches stay in disjoint supports is needed here.
In fact the [restart's disjoint neighborhoods](angle_restart.md#3-reopening-inside-a-private-ball) stay on their own side off the punctures, since the initial component in \(X-T_U\) is confined to \(U^+\), and the restarts only enlarge the deletions. Thus a witness on each side can use the restart without identifying any open sites across the list. The added punctures themselves need not avoid one another.

## 7. Scope of the pressure bound

Under §5 both alternatives give, with no restriction on degree in the name graph,
\[
         \max_{v\in X}\deg_X v
                 \ge h^{\lambda+\chi-o(1)} .
\]
In the fan alternative the actual lower bound is \(h^{1-\chi-o(1)}\), larger since \(a<1+1/400\). In the other it follows from (4). Thus in the indicated mark regime at a polynomial parent bill some **actual** high vertex is necessary, even if a single high name could otherwise have arisen from the geometry of a cell. For each fixed \(\tau<1/400\) one can choose \(\xi,\lambda,\chi\) so that \(\lambda+\chi>\tau\), using the allowed terminal support parameters of §3. When \(V=V(X)\) this high vertex is a marked label in either case.

More generally for the angular alternative alone one can impose \(B_{w(P')}=o(h)\), \(R=o(h)\) and \(|S|\le h/32\) directly. The common deletion then has order \(o(h)\), and the angle construction works when \(D/(sR)\to\infty\), using the actual order of that deletion in the degree estimate. Formula (3) is not used for the two alternatives at polynomial h. The earlier high-threshold application of (3) alone is redundant under the stronger global width comparison identified in §3.

A [nested lower selection](nested_lower.md#1-physical-statement-and-the-returned-alternative) supplies the privacy assumptions on closed cells. It need not give the mark bounds of §5 or the needed expansion scale at every parent. In particular polynomially many genuine angular turns caused by a few high labels have not been excluded. These arguments do not establish an absolute vertex ceiling.
[Finite checks](expander_port_pressure_check.py) and [receipt](expander_port_pressure_check.txt) test 152 enlargements, 367 block groups, 518 required pairs, the bag projection at every tested cut, and angular witnesses after both kinds of deletion. Dyadic exclusion and the asymptotic inputs are separate mathematical steps.
