# A simultaneous first-connection bill inside each returning component

1 January 2027 UTC. This complements [distinct critical components](radial_uniform_components.md). It counts every decrease of the number of components in the reached part of an exterior region, even when one eventual component serves many distant attachment sets. It uses the actual induced distance layers. A large degree at one boundary label causes no multiplicity charge. The estimates on real stars can be applied on an arbitrary closed weak side at its own order.

## 1. First connections at a boundary

Take a finite simple dyadic-free graph X of order w at most \(2N\), with z sites below degree three. It need not be connected. Use \(p=1/(1-\delta),\ q=1+p,\ b=p/q\) and the uniform inputs of [the blockwise representative bound](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host). Let Y be any nonempty set of actual sites. Write \(a=c(X[Y])\) for the number of components in Y. Omit the components of X missing Y. On the remaining sites use ordinary distance to Y, denoting by \(U_j\) the sites at distances 1 through j. We omit all internal Y edges in counting components of \(X[U_j]\).

Every component of \(X[U_j]\) contains a distance-one site, by a shortest path down to Y. Thus the number \(k_j\) of these components is nonincreasing for \(j\ge1\). Put \(k_\infty\) equal to its eventual value. For \(j\ge2\) call the \(k_{j-1}-k_j\) mergers *of depth j*. This counts new connections, including a simultaneous merger of m previous parts as \(m-1\). It is distinct from counting mandatory geodesic ancestors. Geodesicity is used here only to place real sites in layers. These are not counts of inward edges at one vertex.

The following statement allows a different final depth in each actual component of \(X-Y\). Simply take X to include the chosen initial portion of each component and all of Y, with the true induced edges, and count z in this very graph. Distances to Y are unchanged under this truncation.

There is a choice of at most \(a-1\) exceptional mergers in total. After excluding those, let \(h_t\) be the count with depth above t and \(D_t\) the sum of their depths **minus one per merger**, for each integer \(t\ge1\). Then
\[
 \begin{split}
       t h_t\ \le\ D_t &\ll z+
             w\left(\frac{h_t}{w}\ln(2+w/h_t)\right)^b,\\
       h_t &\ll z/t+w t^{-q}\ln^p(2t).                         \tag{1}
 \end{split}
\]
Use zero for the nonlinear term when \(h_t=0\). The exception list is chosen once, before any t. In particular when Y is connected there are **no** exceptions. The proof includes literal disjoint edge spending over several different scales on one common support.

## 2. The exact loss to disconnected labels

Write \(\mathcal T\) for the actual crossing edges between Y and \(X-Y\). At level t associate to every component of \(X[U_t]\) the parity of the selected \(\mathcal T\)-edges whose outside feet lie in that component. Consider first all vectors on \(\mathcal T\) having even total parity at each final component of \(X-Y\). On this vector space the level-t functionals span a space \(V_t\) of dimension \(k_t-k_\infty\), since every level-t component has at least one incident crossing edge and the only resulting constraints are the final-component sums. The \(V_t\) form a decreasing sequence of subspaces as each class is a union of earlier ones.

A vector in this initial domain extends to an even edge set of X exactly when it also has even total parity at each component of \(X[Y]\). Necessity follows by cuts. For sufficiency, in every component on either side pair the odd sites of the given vector and add paths between them modulo two. The Y-side conditions number at most \(a-1\) independently, since the total is already even. Denote by K the subspace of \(V_1\) vanishing on extendible vectors. It has dimension at most \(a-1\). On the true cycle space the level-t map therefore has rank
\[
                    h_t=k_t-k_\infty-\dim(V_t\cap K).
\]
The kernel dimensions decrease, with the decrease between t and \(t+1\) at most \(k_t-k_{t+1}\). Omit precisely this many of the depth-\((t+1)\) mergers, at each t. This proves the simultaneous exceptional-count convention of §1. If desired one can choose actual pivot rows by extending bases from large depths downwards. No prescribed choice of a survivor at a tied depth is required.

## 3. Disjoint initial portions even at different levels

Fix t and use a minimizing blockwise representative for the true level-t map, of rank \(h_t\). Its total number of cyclic edges is at most the right hand side of the first line of (1), by [the physical support estimate](radial_uniform_turn.md#3-simultaneous-witnesses-in-a-smaller-activation-host). Every coarser map is a linear function of this one. At each \(u=2^j t,\ j\ge0\), at least \(h_u\) distinct component parities are nonzero and each has a witnessing **simple cycle** in the chosen support. Indeed the support maps onto the image, and an even set with nonzero parity has at least one simple circuit with that parity. Different witnesses need not be disjoint.

For a nonzero class C at level u, one such cycle has an excursion from Y back to Y whose two outside feet belong respectively to C and to a different class. Otherwise the parity at C would be even. Follow that excursion starting through C. It must reach level \(u+1\) before it can enter another level-u component. Charge one actual edge of its first climb from level \(l-1\) to l for each
\[
                               u/2<l\le u .
\]
For \(l=1\) the edge is the actual incidence into C. Choices within one u are disjoint across classes, since they stay inside the relevant level-u component except for the possible initial Y end. The level bands themselves are disjoint at different dyadic u. Consequently the one support has at least \(\frac12\sum_{j\ge0}2^j t h_{2^j t}\) cyclic edges. This is a count of actual edges without multiplicity.

A retained merger of depth r above t contributes to every term with \(2^j t<r\), so the sum of its weights there is at least \((r-1)/2\). This proves the first line of (1). For the second, either the z term pays or \(th_t\ll w((h_t/w)\ln(2+w/h_t))^b\). First set aside \(h_t<w t^{-q}\), otherwise use \(\ln(2+w/h_t)\ll\ln(2t)\) and \(1/(1-b)=q,\ b/(1-b)=p\).

At a weak side \(U\) of an ordinary minimum, take \(Y=\partial_H U\) and \(X=H[U\cup Y]\). Here \(z\le|Y|\), even if one Y site has arbitrarily many incidences. In addition to the kernel cost of at most \(|Y|-1\), omit \(O(|Y|)\) largest remaining depths. By the second line of (1) the remaining count at **every** threshold t is \(O(wt^{-q}\ln^p(2t))\). In particular the sum of any fixed powers \(0<\gamma<q\) of those depths is \(O_\gamma(w)\). No assumption such as \(|Y|\le w^{1-\epsilon}\) occurs. When Y is empty the assertion is unnecessary.

## 4. Every activation slope at the same later radius

Return to a 2-connected host H of order \(n\le2N\) with at most one low site, and a connected nonempty Y. It can be an entire inner ball. Write \(B_j(Y)\) for its closed j-neighborhood in H, \(S_j(Y)\) for the exact j-layer. Let \(1\le t<T\). In \(B_T(Y)\) retain all depth-r mergers with \(t<r\le T\), putting
\[
                  h=k_t-k_T,\qquad
                  D=\sum_{r=t+1}^{T}(r-1)(k_{r-1}-k_r).
\]
Here Y is connected, so all are active. For every \(j\ge T\) we have
\[
            D\ll 1+|S_j(Y)|+
                     |B_j(Y)|\left(
                       \frac{h}{|B_j(Y)|}\ln(2+|B_j(Y)|/h)\right)^b. \tag{2}
\]
To obtain rank h without paying for later mergers, the comparison need **not** use every level-t functional in the enlarged host. In the original \(B_T(Y)\) choose \(h\) independent class parities spanning that image, including all independent coarser levels by working down from T. A simpler equivalent choice is as follows. For each final component at T, pick one of its constituent level-t classes as a base. Keep the individual parities of all its other level-t classes. On \(B_T(Y)\) they are independent, and remain so on every graph containing it because their coordinate definitions are on the same actual crossing edges. There are exactly h. At a coarser level \(u\le T\) take within each T component the parities of those level-u classes **not containing** its chosen base. They are sums of the selected level-t coordinates, independent already on the smaller graph, and number \(k_u-k_T\). The disjoint charging of §3 now works on the enlarged host, since any excursion to a different level-u class still reaches depth \(u+1\) in H. This proves (2). The definition using bases avoids assuming that all linear relations among the full set of early coordinates persist after enlarging the host.

In fact the identical D charge holds on any actual subgraph between \(B_T(Y)\) and H, with its own low count. When \(h>0\) let \(\bar t=D/h\), so \(\bar t\ge t\). By inversion the activation volume threshold is a small fixed multiple of \(h F(\bar t)\), with \(F(x)=x^q/\ln^p(2x)\). At every later radius before this threshold one has
\[
                              |S_j(Y)|\gg D                     \tag{3}
\]
for D sufficiently large. In particular \(|B_{T+L}(Y)|\gg\min(hF(\bar t),D(1+L))\). The total exposure paid in (3) is the **sum of all the activated depths** above t, with no factor for the number of Y names.

Every minimum separator from \(B_r(Y)\) to \(S_s(Y)\), \(T\le r<s\), also has order \(\Omega(D)\) until that volume threshold is reached. Restore the separator and the inside components as in [the cut proof](radial_uniform_burst.md#2-a-small-cut-would-preserve-the-activation). This restores the whole of \(B_T(Y)\). Apply [the geometric annulus comparison](radial_uniform_annuli.md#2-superquadratic-growth-or-a-larger-global-volume) at this lower cut bound and connected source Y. Its proof uses only the connectedness of the lower balls and the one-Lipschitz distances of the actual layers, so
\[
 \boxed{\quad |B_{T+L}(Y)|\gg\min(hF(\bar t),D L^p)
                   \quad\text{or}\quad n\gg D F(L),\qquad L\ge8 .\quad}
                                                                    \tag{4}
\]
For example \(m\) new component connections at one large layer T give \(D=m(T-1)\) in the test \(t=T-1\). At that layer either the volume is already \(\Omega(m F(T))\), or the actual sphere has \(\Omega(mT)\) sites. The second alternative persists for every subsequent layer up to saturation, even when all m connections occurred inside the same physical component of \(H-Y\).

## 5. A fixed-window criterion in ordinary vertex counts

Suppose the connected starting set Y and thresholds yield \(D\ge\alpha |B_T(Y)|\), for some fixed \(\alpha>0\) and a sufficiently large fixed t. For any prescribed factor \(M>1\), there are a finite K and a lower threshold on t, depending only on \(\alpha,M\) and the uniform constants, with
\[
                            |B_{T+K}(Y)|\ge M |B_T(Y)|.
\]
Indeed \(hF(\bar t)/D=\bar t^{q-1}/\ln^p(2\bar t)\) grows unboundedly, so require this ratio larger than the necessary constant times \(M/\alpha\). If the volume does not yet reach the target, every layer grows by at least a fixed multiple of D by (3), and \(K=O(M/\alpha)\) layers suffice. The condition refers entirely to counts of real reached components, independent of the number and density of their entrance edges.

The reverse interpretation is also useful. A ball with little exposure and slow further growth can pay only a small fraction of its volume as new component connections at sufficiently large depths. It might have had just one component since the first layer, or might have no mergers in the window. Neither event forces the desired hypothesis in general.

## 6. At one hub, including all delays measured from a different root

The proof also permits a connected Y already present in a connected increasing sequence of induced balls about **any** root v. Suppose \(Y\subseteq B_r(v)\). At time j use the graph \(B_{r+j}(v)-Y\) in place of \(U_j\), for \(j\ge1\). Every component meets the neighborhood of Y by connectivity of the whole ball. All Y incidences are present from time one onwards. Thus components can merge and cannot be born later. An excursion to another component at time u must reach some vertex of depth greater than \(r+u\). On its climb charge the real edges at depths \(r+l-1\) to \(r+l\) for \(u/2<l\le u\). They lie in the designated component apart from a possible initial Y site. This uses only the one-Lipschitz coordinate and the upper depth r on Y. Thus (1)–(3) apply with time measured from the original radius r. The cut and annulus calculation applies too since the containing balls still have the specified root v.

In particular for \(Y=\{x\}\) and \(r=\operatorname{dist}(v,x)\), this pays all first joins among the incident sectors at the *same* x, in the order they actually connect off x in the increasing balls at v. Even if x has arbitrarily many incident edges, one can use the sum of all activated delays in (2). No bound on the number of edges in one sector is charged.

## 7. One bound across every earlier radius

Fix any root v and final radius T. Use the actual graph on \(B_T(v)\), of order w and low count z. For \(0\le r<T\), let \(k(r,j)\) count components in the induced band of distances \(r+1,\ldots,r+j\). Write \(h(r,t)=k(r,t)-k(r,T-r)\) for \(1\le t\le T-r\). Then
\[
                 \sum_{0\le r\le T-t} h(r,t)
                          \ll z+w\,t^{-p}\ln^p(2t).             \tag{5}
\]
Here \(h(r,t)\) counts actual new joins beyond depth t relative to that inner ball which have occurred by time T. Neither z nor the low count on a given internal sphere is multiplied by the number of earlier levels.

Indeed for one residue of r modulo t take the joint map of the individual class parities used in §4, one system per r with \(Y=B_r(v)\) connected. The total rank is at most the sum h of those ranks. At every r choose a basis consisting of h(r,t) of its classes. The same representative carries simple witnesses for all of these, spending t separate climbing edges per class between levels r and \(r+t\). These edges are disjoint within r by the distinct reached components, and between r by the level bands in the fixed residue. Thus \(th\ll z+w((h/w)\ln(2+w/h))^b\) and \(h\ll z/t+w t^{-q}\ln^p(2t)\). Sum over the t residues to obtain (5).

Consequently after dropping \(O(z)\) of the largest delays among **all** these merger occurrences over all inner radii, the remaining delays have bounded aggregate moments \(O_\alpha(w)\) at every \(0<\alpha<p\). This version records only the actual first connection through a layer and allows the connecting path itself to be arbitrarily long compared with that layer number.

## 8. What a large first layer at few labels forces

At an ordinary or one-defect order minimum let Y be any nonempty proper set of h labels, \(m=|E(Y,V-Y)|\). Every component off Y has a label by connectedness. Then at the first layer \(U_1\), except for \(O(h)\) **sites**, the connected components have one or two sites each. In particular
\[
        k_1\ge m/2-O(h),\qquad
         k_t=O\big(h+n t^{-q}\ln^p(2t)\big)\quad(t\ge1).          \tag{6}
\]
No connectedness of Y is imposed. Thus for any fixed positive \(\epsilon\), when \(h=o(n)\) but \(m\ge\epsilon n\), a positive fraction of n distinct component joins must occur through a bounded number of distance layers, with the bound depending only on \(\epsilon\) and the uniform constants.

Here are the finite charges. A site outside Y with two neighbors there gives a length-two projection. The projection is simple by square exclusion and dyadic-free by lifting, so \(O(h)\) sites suffice by the linear edge bound. The entire incidence count from these sites to Y is \(O(h)\) as well, by applying that edge bound to their union with Y. Hence \(|U_1|\ge m-O(h)\).

In \(X[U_1]\) take a maximal vertex-disjoint packing of two-edge paths and let R be its covered sites. Extend each by one actual edge to Y at each end. Equal labels give a square, and distinct labels give a length-four projection. These open parts are disjoint and a repeated pair would give an octagon. Thus \(|R|=O(h)\). Outside R the first layer has maximum degree at most one within itself. Each site there touching R gives a length-two path between a member of Y and a member of R. The order of that projection on \(Y\cup R\) is \(O(h)\), so there are only \(O(h)\) such sites. Together with their at most one additional neighbor apiece and R, this pays all components having more than two sites. The first estimate follows.

Finally \(k_\infty=O(h)\) by [the earlier-neighbor component charge](shared_cut_returns.md#2-consequences-for-weak-vertex-separators). Explicitly remove a vertex of degree at most three and use a 2-degeneracy ordering of the remainder from strict ordinary comparison. In each component outside this vertex and Y its earliest site needs an earlier Y neighbor or an edge to the removed vertex, except possibly at the one global low site. Each Y label can pay at most two later neighbors and the removed site pays at most three. A vertex of degree at most three exists, since otherwise deleting any vertex would leave a smaller witness. Restoring the vertex creates at most one extra component. Apply (1), allowing at most \(h-1\) omitted mergers, to obtain the second estimate in (6). A bounded merger depth does not bound the number of vertices on the paths making the connection.

## 9. A separate fixed-window proof using only the weak path estimate

The growth criterion of §5 has a route independent of the uniform power exponent and the ordinary multiplicative margin. Use just the uniform weak path statement of [Vivian 806](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ddf53e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md) with its finite-test inputs. For this use one can work directly on \(B_T(Y)\) in §4, without minimizing any quotient representative.

At each \(u=2^j t<T\), choose \(k_u-k_T\) different level-u classes with nonzero parity in \(B_T(Y)\). There is one witnessing simple cycle for each. Its excursion to a different class reaches level \(u+1\). Follow it from the chosen class. Take its vertices strictly between the last visit to level \(\lfloor u/2\rfloor\) before its first visit to level \(u+1\), and that first upper visit. These vertices form **one contiguous path** of at least \(u/2\) sites in the same actual nonbridge block as the witness. They are at levels \(\lfloor u/2\rfloor+1,\ldots,u\) and in the specified class. Thus the paths, not only their charged edges, are disjoint over all the classes and scales. This uses no prescribed disjointness of the witness cycles themselves.

Write S for their total order and m for their number. The sums in §3 give
\[
                         S\ge D/4,\qquad m\le2D/t.
\]
For the second inequality each depth r contributes at most \(\sum_{2^j t<r}2^j\le 2(r-1)/t\) to the count. These paths remain in genuine nonbridge blocks of any containing graph. Thus at any later horizon J, applying the weak theorem to \(B_J(Y)\) gives for every \(\eta>0\),
\[
                  D/4\le\eta |B_J(Y)|+
                         C_\eta(1+|S_J(Y)|+D/t),
\]
absorbing the old possible low site and the bounded order ratio into \(C_\eta\). Take \(t\ge 16C_\eta\), and D large enough at this fixed \(\eta\). If \(D\ge\alpha |B_T(Y)|\) and the later volume is still at most M times this initial size, choose \(\eta\le\alpha/(32M)\). Each intervening sphere then carries \(\Omega_{\eta}(D)\) sites. This proves the fixed-window criterion with a window constant depending on \(\alpha,M\) through these finite-test coefficients, even if the power law is set aside. The same extraction works with the component counts of §6 or with the rank-selected nonexceptional mergers of §2 on a disconnected label set for a fixed final host.
