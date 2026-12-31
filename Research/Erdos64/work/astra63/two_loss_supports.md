# Packing real two-contact supports above the order of the comparison

31 December 2026 UTC. This extends [fixed terminal scale](terminal_scale_matching.md) from order at most N to **arbitrary ambient order**, subject to a single finite lower test on N depending only on the requested through price. Every support in the conclusion is physical, including its two contacts. There is no allowance for payment by unbounded degrees. The input constants are unevaluated, including in the small-order license. This is a written proof conditional on those inputs.

## 1. Statement and finite comparison

Let N be the [one-defect order minimum](terminal_comparison.md#exact-reduction), with infinity allowed. For each fixed \(J\ge1\) there are finite \(B_J,C_J\), independent of the host order, with the following property provided \(N>B_J\).

Take a finite simple dyadic-free graph G on n sites and mark an arbitrary set \(Z_0\) containing all sites of degree below three. A candidate is a nonempty connected set U with exactly two different exterior neighbors x,y in G. Require

* its closed support \(U\cup\{x,y\}\) to miss \(Z_0\) and have at most \(B_J\) sites;
* the maximum length of an x,y path with nonempty interior in U, using no other vertices, to exceed J.

For **any** maximal packing of candidates disjoint on closed supports, of size p,
\[
                            n\le C_J(1+|Z_0|+p).                   \tag{1}
\]
One may also insist that U be minimal by inclusion subject to the contact, avoidance and price tests before imposing the size bound. No bound on host degree, number of incidences meeting the marks, or order of G relative to N is assumed.

The size bound and \(N>B_J\) ensure each retained candidate is a true ordinary chain at its two exterior contacts, with the actual joins. The cycle uses and ordinary numerical consequences in [the fixed-scale proof §4](terminal_scale_matching.md#4-cost-on-an-actual-cycle) therefore hold without bounding n. This result alone does not put many chosen supports on one cycle. It also does not establish the finite lower test \(N>B_J\).

We specify the order in which constants are chosen. Let \(D,A\) be the size and order coefficients of [fixed terminal scale §1](terminal_scale_matching.md#1-fixed-price-matching-theorem) for this J, so that in an eligible graph of order at most N with no candidates of size through D, and at least three marked sites (when possible), order is at most \(A(1+\#\text{marks})\). Take \(A\ge1\) and \(R=\lceil100(A+D+1)\rceil\).

All subsequent constants will be fixed in terms of R or absolute. In particular every local use below of a graph on at most a fixed number of sites \(M_0\) in a one-defect comparison will be legitimate by including \(M_0\) in \(B_J\), then requiring \(N>B_J\). The global density bound on projected graphs uses the [arbitrary-order edge estimate](marked_girth_density.md#4-passing-to-arbitrary-degrees), not an order-minimality test in the projection.

## 2. Testing all physical restrictions with one additional site

We first show that if there is no candidate of size through D for a given marking \(Z_0\), then
\[
                               n\le C(1+|Z_0|)                    \tag{2}
\]
for a fixed C. Here and below D is from the previous paragraph. The argument does not enlarge D when finding a candidate, only when licensing comparisons. If minimality of U is required, first note that a candidate of size through D always contains one minimal U with closed support still of size through D and with the same avoidance. Indeed every exterior neighbor of a subset of U lies in the original closed support.

Form tests as follows. Use \(F=G[S]\) on any set of real sites. At any subset of S with at least one actual exterior G edge at each, retain **one** such incidence per site, replacing the other ends by one new vertex z outside F. There is no extra comparison edge between different retained sites. If no site is so designated, omit z. Require the resulting simple graph \(\widehat F\) to be dyadic-free. Write
\[
                 E=\{v\in S:\ v\in Z_0\text{ or }
                                   d_{\widehat F}(v)<d_G(v)\}.
\]
Thus every site off E in S has its full degree, with at most one actual external incidence represented by the added site. It is important that z **never counts in E**. This site is used only in a single test graph. A simple cycle there is not asserted to be a simple cycle in G.

There are two ways of inheriting this test.

* When restricting F to a subset of S retain the designated incidences there. This is always an eligible test, and among retained sites only those losing ordinary neighbors need be added to E.
* When omitting some more sites K, one can try to merge the incidences into K together with any old ones to z. To retain all affected degrees one needs no duplicates and no dyadic in this new graph. When the test succeeds it is an ordinary eligible test as defined above. The incidences still have true witnesses outside the new real support, either in K or beyond S. A site represented twice would be a duplicate and is not retained in a successful fold.

Set, with natural logarithms,
\[
             g(s)=\frac1{10+\log s},\qquad W(s)=s(1+g(s)).
\]
For a sufficiently large constant C to be chosen below, if (2) fails take a test of **least** order \(m=|S|\ge R\) satisfying
\[
                              W(m)>C(|E|-2).                     \tag{3}
\]
The unaugmented host is eligible. The minimum exists in this one finite G. This minimization is not over candidate shores, nor does it alter N.

### A bounded initial range

We may prescribe any sufficiently large finite lower bound \(m_0\) for m after C is fixed, and include \(m_0+1\) in \(B_J\). Indeed suppose \(m\le m_0\). Mark E and z if present in \(\widehat F\), padding to three marks. All low sites are marked. Any candidate disjoint from these marks in \(\widehat F\) would be an actual candidate in G. In detail, none of its open sites has an edge to z, since neither contact is z. All their G stars are therefore intact, the same exterior pair is valid in G, and the contact and open sites miss \(Z_0\). The passage uses only actual edges. By the absence in G, [fixed terminal scale](terminal_scale_matching.md) now gives
\[
                                m\le A(4+|E|).
\]
For \(|E|\le2\) this contradicts \(m\ge R\), and otherwise \(m\le7A(|E|-2)\), contrary to (3) at \(C>14A\). This is the only invocation of the original fixed-scale theorem. In particular we do **not** assume that a sparse budget in (3) alone gives the expansion exponent needed at small orders.

## 3. Expansion of the real graph F

Take \(C>10R\). First F is connected. Any real component of order \(s<R\) contains a member of E. Otherwise the whole component with its optional single added site has all its real sites full. This contradicts the order comparison after pruning the possible extra leaf. If it is a leaf its removal costs at most one bivalent, and a full ordinary component cannot disappear by that removal. If F is disconnected, apply minimality to each component of size at least R and the small-component bound \(W(s)\le2R|E\cap V_i|\) to the others. Summing contradicts (3) if at least one component has order at least R, since g decreases. If there is none, \(m\le R |E|\) contradicts (3) for \(m>10R\).

For \(U\subset V(F)\), \(1\le s=|U|\le m/2\), let \(Y=N_F(U)-U\), \(h=|Y|\). Suppose \(h\le s/2\) and \(s+h\ge R\). Apply minimality in (3) to \(U\cup Y\) and \(S-U\). New damage is confined to Y, at most twice per site counting the two tests. Thus
\[
               W(s+h)+W(m-s)\le C(|E|+2h-4)
                                         <W(m)+2C(h-1).
\]
The left side exceeds \(W(m)\) by at least \(s(g(3m/4)-g(m))\). Hence \(h\gtrsim_C s/(10+\log m)^2\). When \(s+h<R\), connectivity suffices. With \(m_0\) large enough in terms of C and R, F has vertex expansion at least \(1/t\), \(t=m^{1/1000}\).

Use the [mixed robust-link consequence](marked_dose_tail.md#2-a-finite-expanding-graph-input) on F. It uses just physical dyadic exclusion and expansion, not the later marked cost assumption of that note. There is an induced graph \(I=F-K\), with \(|K|\le t^{83}\), of expansion at least \(1/(2t)\). Call a site of I robust if it belongs to the giant after any at most two other sites are removed. There is **no robust-to-robust edge**. Further, no connected open side of size at most \(4t\) with exactly two robust exterior neighbors has a nonconstant through menu of difference gcd one or two. These through prices in I are unaltered physical lengths.

The [maximal small sides](pocket_torso.md#2-separate-all-small-sides-at-once) in I are the maximal nonempty connected sets of size at most half with at most two exterior neighbors. They have size at most \(4t\), are disjoint and nonadjacent, and all remaining sites are robust. Each of their one or two exterior neighbors is robust. The graph I is connected and large.


## 4. The same two loss credits at each small side

Start with \(K_0=K\cup\{z\}\) in \(\widehat F\), omitting z when absent. At step \(i=0,1,2\), for each power \(2\le q\le 2t^2+4\) choose a maximal list of q-edge paths between different \(K_i\) sites, internally avoiding \(K_i\), with disjoint open interiors. A list at one price projects to a simple graph on \(K_i\), since a parallel pair would double to a dyadic. Any dyadic cycle in this projection lifts using one traversal of each path to a simple dyadic in \(\widehat F\). Therefore each list has \(O(|K_i|)\) members at **arbitrary** host order. Put \(T_i\) equal to the union of the open interiors over these powers and put \(K_{i+1}=K_i\cup T_i\). Then
\[
                      |T_i|=O(t^2|K_i|),\qquad
                      |K_3|=O(t^{89}).
\]
On any set of at most \(t^2\) sites avoiding \(K_{i+1}\), retaining any chosen incidences to \(K_i\) and folding their ends to one site is safe. A duplicate or new dyadic would otherwise extend to one of the omitted paths. A cycle using the same old end twice would already be a dyadic. This argument uses the original eligible \(\widehat F\), not a graph produced at an earlier step of the fold.

Call sides meeting \(K_3\) exceptional. There are \(O(t^{89})\), of total order \(O(t^{90})\). Consider any other side U with its poles, meaning the original one or two I-neighbors. At step i keep U together with all of its poles outside \(K_i\). If a retained pole belongs to \(T_i\), try again at the next step. This costs at least one of the two poles, so some step through 2 succeeds. Retain all real edges induced by these sites and every edge from U into \(K_i\), with those ends merged. Do not require any marked incidence at a retained pole. The safety just proved makes this an eligible test. By §2 every ordinary site of U outside E still has its full degree. Every neighbor it had in F either lies in its side or among the retained poles or was put in \(K_i\), and any previous exterior incidence was included by z.

Write \(s=|U|,\ q\le2\) for the number of poles still retained and \(e_U=|E\cap U|\). The order \(s+q<m\) test has at most \(e_U+q\) losses. Thus when \(s+q\ge R\),
\[
                 s(1+g(s+q))\le W(s+q)
                         \le C(e_U+q-2)\le C e_U .             \tag{4}
\]
This is why (3) uses a subtraction of **two**. The poles may have high degree or many incidences to K.

## 5. Paths after removing the damaged sides

Call a side clean if it is nonexceptional and \(e_U=0\). It has fewer than R sites by (4). A bad side is any other side. For a clean side with **both** original poles outside \(T_0\), the step-zero comparison uses both original poles and the common folded site for \(K_0\). When testing passages keep only edges touching U, including all its incidences to those poles and the folded site. The new apex is omitted if unnecessary.

We claim there is a fixed \(h_R\) bounding the number of successive clean sides on any simple path of distinct robust sites outside \(T_0\), each step using an open passage of one of these sides. To verify this take the two-terminal core of each step, in I without the folded site. The core is the union of its simple through paths. As usual it is a chain of blocks, including bridges. Every component of the side off this core has a unique joint by the block tree. This joint cannot be either exterior pole, since the open side itself is connected and touches both poles. Every off-core component has an apex incidence after the fold, since otherwise the component and joint would contradict the one-defect comparison after pruning a possible leaf. This is a bounded test in one side.

Each internal bivalent of the core therefore has a direct edge or an entire private attachment to the same folded apex, with full internal stars. Pick one such decoration at each bivalent. Each nontrivial decoration has an arm of power cost, including 2. Use the common-neighbor test or identify its ends, obtaining a simple graph with at most the merged site deficient and applying the one-defect comparison. Interior pieces of different decorations are disjoint. Selected core lengths are precisely the original through lengths. The core is not a single edge. By the exclusion in §3 its lengths agree modulo some integer greater than two. There must be an internal bivalent, for example by the [two-spare step](fixed_two_spare_step.md) on a nonbridge block of the core if there is one.

The [bounded nonbare path theorem](nonbare_path.md) gives the asserted \(h_R\), using its one-apex-incidence version. Specifically, if a longer chain occurs, use just \(h_R+1\) steps. The support order with all decorations and poles is at most \(2+(R+2)(h_R+1)\). Take \(m_0\) large enough that this is below \(t^2\), so the **joint** fold with these poles is safe at step zero. Different sides have private interiors off the robust sites and only share the common apex for selected decorations. No decoration at a robust site is required. The [local comparisons for the slots](armed_slots.md) in this invocation use bounded orders, which we include in \(B_J\). Indeed the exact-branch and minimum-valuation tests there are within one bounded decorated slot. The recurrence theorem on the fixed list of allowed bounded sizes uses model-independent arithmetic and the stated physical arm exclusions, not an additional order assumption on the ambient graph. Thus this use of \(h_R\) does not require an order comparison above our fixed threshold.

Remove the bad interiors and also designate the following set X of sites to avoid:
\[
     K_0\cup T_0,\qquad
     \text{all poles of bad sides},\qquad
     E\text{ on robust sites}.
\]
Regard z as in X when present. In the remaining graph every simple path has length at most
\[
                             L=(R+2)(h_R+3).                   \tag{5}
\]
Indeed a path with robust sites visits them in a simple order. Between successive ones it traverses exactly one clean side since there are no direct edges and distinct sides are nonadjacent. The two poles avoid \(T_0\). The initial and final portions take at most one more side each, and a path missing all robust sites is in one side. This proves (5), even for a side originally incident with a removed pole.

## 6. Counting the rest by bounded comparisons only

Let Y be the remaining real sites. Every site of Y has degree at least three in \(\widehat F\), and all of its neighbors there lie in \(Y\cup X\). This last point uses the removal of the **poles** of bad sides, so X does not need to include the bad interiors.

There is a constant \(D_L\) such that
\[
                              |Y|\le D_L|X|.                   \tag{6}
\]
Take a depth-first spanning forest on Y. Its height is at most L in edges. At any one depth consider a whole rooted subtree U there. Every exterior neighbor belongs to X or a smaller depth since undirected depth-first edges run only between comparable sites. Keep the edges meeting U and merge all exterior labels into one if there are any. A duplicate gives a power path of length two. Otherwise we may force a dyadic using only a bounded-order comparison even if U itself is very large.

For detail, the graph after merger has all U sites full and possible deficiency only at the merged label. Prune that label if it is a leaf, creating at most one bivalent. A simple path in the test has at most \(2L+2\) edges, by splitting at the label. A bounded-order subgraph with the same degree requirements exists by [depth-first pruning](apex_one_defect_band.md#2-finite-pruning-when-the-base-has-no-two-defect-example). Namely start at a depth-first tree root and at every retained site select three neighbors, or two at the possible bivalent, adjoining the tree paths up from them. Each retained child subtree first entered by a request from outside is requested by an ancestor, with at most three requests per ancestor. Thus every retained vertex has at most \(3(2L+3)\) retained children. Order at most \((6L+12)^{2L+4}\) suffices. This is a fixed further lower requirement on \(B_J\). There are no loops or duplicates in this comparison. It forces a dyadic in the merger, which must open between two **distinct** exterior labels through U, since \(\widehat F\) itself was dyadic-free. In the no-label or pruned-label case this is an outright contradiction.

We get one power path through each such subtree at that depth, of length at most \(L+2\). The paths avoid the earlier labels internally and are disjoint off those labels. Project separately by power as in §4. The number of subtrees at this depth is \(O_L(1)\) times the total number of sites in X and earlier depths. Iterating over at most \(L+1\) depths gives (6). A path that starts at z in this projection is a path in \(\widehat F\). We use its dyadic exclusion as required for an eligible test and never assert that all projected cycles through z are cycles of G.


## 7. Paying the robust sites without a growing coefficient

Let \(\mathcal B\) consist of the nonexceptional bad sides, and put \(b=|\mathcal B|\). Each such side contains at least one member of E. Put \(e\) equal to the number of robust sites in E. Write \(s_U=|U|\). The counts in §§4–6 give a fixed \(D_0\ge1\) such that
\[
                   m\le \sum_{U\in\mathcal B}(s_U+D_0)
                                  +D_0 e+D_0 t^{90}.           \tag{7}
\]
Indeed the exceptional interiors, K and all \(T_i\) cost \(O(t^{90})\) sites. Each exceptional side has at most two poles. The other sites in X are charged to \(2b+e\) before using (6). In particular the cost \(D_0\) per nonexceptional bad side does **not** grow with the size of that side. Neither \(D_0\) nor L depends on C.

Choose a fixed \(S_0\ge R\) large enough that
\[
                          s g(s+2)\ge 20D_0
                            \qquad(s\ge S_0).
\]
Take \(C>100(S_0+D_0+R)\). For all \(m\ge m_0\) sufficiently large we have \(g(s+2)\ge4g(m)\) whenever \(s\le4m^{1/1000}\). Thus (4) gives, for each \(U\in\mathcal B\) with \(s=s_U\ge S_0\),
\[
                    C e_U\ge (s+D_0)(1+2g(m)).
\]
Indeed on top of \(s(1+2g(m))\) the available room is at least \(s g(s+2)/2\). If \(s<S_0\) the same bound follows from \(e_U\ge1\) and the choice of C. Also \(C e\ge D_0 e(1+2g(m))\). Hence
\[
        C |E|\ \ge\ (1+2g(m))(m-D_0 t^{90})
                        \ >\ W(m)+2C
\]
once \(m_0\) is sufficiently large, since \(m g(m)\) dominates \(t^{90}=m^{.09}\). This contradicts (3).

For clarity about parameters, choose A,D,R first. Then fix the chain bound \(h_R\), L and the absolute projection constants in (6), hence \(D_0\). Choose \(S_0,C\) and finally \(m_0\) to meet all preceding large-order inequalities, including the \(C\)-dependent expansion bound. Include \(m_0+1,D\), the bounded slot and chain comparisons of §5 and the pruning threshold of §6 in \(B_J\). No comparison depends on the order of an actual host above these thresholds. This proves (2).

## 8. The packing and what is still required

For a maximal packing, mark all its closed supports as well as the original \(Z_0\). A candidate of size through D now missing those marks would also be eligible for the original packing. Use the inclusion-minimization observation of §2 if necessary. Thus (2) gives (1) upon increasing the coefficient by the fixed support bound.

By keeping marks even where many edges touch them, this estimate requires the **closed** supports themselves to avoid the marked sites. It implies in particular a physical vertex-packing conclusion. Each retained portion together with its two contacts, using just edges meeting the open portion, has all open sites full. Pruning a possible leaf at either contact gives a nonempty graph of minimum degree at least two with at most two bivalents. This is the [usual pruning and chain test](terminal_scale_matching.md#2-a-local-order-bound). It needs only \(N>B_J\) for the one-defect comparisons. A bridgeless interior was never presumed.

The logical form without an order premise is a dichotomy. Either (1) holds at arbitrary host order or there is an ordinary one-defect example through the fixed finite order \(B_J\), giving a minimum-degree-three counterexample of order at most \(2B_J-1\) by the [two-copy rule](terminal_comparison.md#exact-reduction). This is not an effective search through \(B_J\). It is not a proof that the first alternative holds under the absence of small **subgraphs in the host alone**. No assertion of a universal lower bound on N greater than the required finite license is made.

[Finite tests](check_two_loss_supports.py) and [receipt](check_two_loss_supports.txt) check small projections, nested folds, damage inheritance, the coefficient accounting and bounded-depth pruning. They do not certify the expansion input or the comparison constants.
