# Pass 576 — bare hub comparisons and a fixed-exterior power-path bank

30 December 2026 UTC. Removes the need to find an alternate replacement core for a substantial common-receiver branch of [Passes 574–575](Pass-574.md). A bare smaller comparison yields either many local exterior-to-receiver variations or a bank with actual power paths between its bases **in the fixed exterior with all of those slots and the receiver removed**. The conclusion is for a true one-defect minimum; the growing isolated-body setting below N still requires a separate degree/completion license. No absolute ceiling is claimed.

## 1. Bare anchor tests, without an ordinary replacement core

Let G be the actual one-defect minimum H_N, or a simple dyadic-free graph of order <=N to which the same strict comparison applies (minimum degree two, at most one bivalent vertex). Take a bank of k>=2 nonbare actual private slots to a common actual receiver y, with distinct exterior bases x_i. Each open slot has at least one vertex and all its full physical stars are private to that slot except for the two stated exterior contacts. The menus A_i need not be equal for this section.

For a selected subfamily I denote by H_I the actual exterior after removing its entire open slots and their slot edges, retaining all bases and y. Require H_I to have degree at least two at its selected bases and at y. No other exterior vertex loses any incidence. This degree guard guarantees the following two simple comparisons whenever |I|>=2:
* **Zero test:** identify all selected bases and y to a single hub, without adding any core or artificial edge. If there is an unwanted loop it is an original exterior one-edge path between two distinct merged anchors; a duplicate supplies an actual two-edge path between two distinct anchors via their common neighbor. These are tiny power paths of length 1 or 2. Otherwise the new graph is simple, the merged hub has degree at least three, no new low vertex exists, and its order is strictly below N.
* **Two test:** add a single fresh vertex z adjacent by one unit edge to each selected base and to y. The hub has degree |I|+1>=3; each selected base and y gains one incidence. The graph is simple and smaller than G, since the at least two removed open interiors pay for the one new vertex. It again has no new low vertex.

Thus a clean comparison must contain a dyadic. In the first case a new cycle through the identified hub opens to a simple actual H_I path between two distinct old anchors, of dyadic length, with its open interior avoiding *every* merged anchor. If both incidences came from the same old anchor the whole cycle would already be present in H_I, impossible. The tiny loop witness is an edge with no interior. For a duplicate, if its common neighbor itself was merged then there was already a tiny loop; otherwise its two-edge opening has no other merged vertex internally. In the second case a new cycle consists of a simple H_I path between distinct original anchors, with two unit hub edges, giving dyadic price after adding two. Neither comparison requires any raw menu as replacement.

This is a special case of a more general bare interface test: attach selected bases to a new hub by zero or unit interfaces and attach its receiver by zero or unit as well; if the **bare** degree guard and smaller order hold, a new dyadic (or explicit tiny collision) is a pair witness of price t+epsilon_i+epsilon_j or a receiver witness of price t+epsilon_i+h. In contrast to [Pass 574](Pass-574.md), the receiver witnesses need not lift because there is no substituted raw core. The two uniform bare tests above are sufficient for the results here. Do not use arbitrary mixed-bit assignments without separately checking the bare hub degree and exterior degrees.

## 2. The single-removal unary test

For every selected base define U_i as the exact menu of simple x_i-to-y paths in the actual graph H_{i} with **only its own** slot removed. Other slots remain physically intact. Assume the two anchor H_{i} degrees are at least two. Then necessarily
~~~
                              U_i+1 hits a power.           (1)
~~~
If H_{i} already has the direct x_i-y edge, it offers 1 and the shifted price is the tiny 2. Otherwise add that actual missing edge. Each endpoint is now full, no other degree decreases, and the new graph is strictly below N because the slot's open interior was removed. A forced dyadic must use the new edge, yielding (1). This conclusion has no equal-type or core-margin assumption. For example, if A_i offers the value 1, this replacement would give an actual smaller dyadic-free graph: the added edge can only lift to the original direct slot edge. Such a type cannot occur with this degree guard in H_N.

Call a base **good** if
~~~
                        U_i and U_i+2 miss all powers.     (2)
~~~
This is a property of the full actual single-removal exterior, including all other original slots and tiny powers. At a base that is not good, (1) and its failure of (2) give witnesses at two adjacent offsets (0 and 1, or 1 and 2). With d_i=min U_i, p_i=max U_i, either there is a real difference-one pair in that menu or
~~~
                              p_i+2 >= 2d_i.                (3)
~~~
Indeed if p_i+2<2d_i, the interval [d_i,p_i+2] contains at most a single power, making the two witness prices differ by one. The tiny value causes no exception to that argument. This is a same-endpoint exterior switch-or-spread condition, not a claim that both paths stay in a private bare region.

## 3. Good bases yield a **fixed**, receiver-deleted exterior bank

Take any retained subset F of at least two good bases satisfying the degree guard for H_F. Since H_F is an actual subgraph of H_{i} for i in F, (2) excludes every base-to-y power witness of the zero test and every base-to-y power-plus-two witness of the two test. Thus both comparisons produce **base-to-base** witnesses. For a pair i,j in this set, the zero and two tests yield in the same pair-removal menu T_{H_ij}(x_i,x_j) both a power and a power-minus-two. Therefore either the menu has a genuine difference-two pair or p_ij+2>=2d_ij, exactly as in Pass 575, but now there is **no requirement to find any replacement core Q, even for a costly stopped-type case**.

There is a stronger localization in the zero test. Fix the whole good bank B and define
~~~
             J = H_B - y,
~~~
the original exterior after deleting the open interiors and edges of **all** its slots and deleting the actual receiver. For every F subseteq B of size at least two under the degree guard, the zero comparison gives two distinct x_i,x_j in F with an actual simple path of power length between them, missing y and all other bases in F internally. This path cannot traverse any of the unselected B\F slots either. Those slots have only their two actual outside contacts (its base and y); traversing an open interior and returning to the base would repeat the base, and going through to y is forbidden. A slot's possible direct base-y edge also cannot occur on a y-avoiding path. Thus the witness lies in the **same fixed graph J**, not just a different pair-removal exterior for each comparison. In the pair case every two good bases are joined by a power path in J. In the full-subset case its open interior misses every other selected base. Neither statement says the chosen witnesses for different tests are disjoint.

The positive two test may still return a base-to-base path that visits y. If it avoids y, the identical argument puts it in J. If it visits y, its two exterior legs are genuine disjoint passages except at y and each belongs to the corresponding U_i. Keep this separate case rather than erroneously projecting that path into J. The fixed graph J can still contain other portions of the host, including slots from outside this bank. It is not automatically bare or contained in a single isolated side E.

Consequently for a large bank with common receiver and the degree guard on every subfamily of size>=2 we have a dichotomy:
* Many non-good bases: each has the actual one-step variation or almost-doubling spread (3) in its own single-removal base-to-receiver menu.
* Many good bases: every pair has the common-receiver-deleted actual power path and the two-offset switch/spread test above. The good bank has the indicated fixed-exterior A-path property for all subfamilies.

Taking the larger class loses at most a factor two. This is quadratic pair evidence in the latter branch, not just one arbitrary power witness. For the former, the exterior paths are real but may overlap heavily.

### An additional forest restriction

Suppose in the good-bank branch J is a forest. Then all good bases are in one component and have a unique exterior path in J. The zero comparison forces its distance q_ij to be a power. Whenever q_ij!=2, the two-test witness for that pair must visit y: otherwise it would be the very same unique path in J, and q_ij and q_ij+2 cannot both be powers except at q_ij=2.

Fix an actual unary power P_i with P_i-1 in U_i. For good bases P_i>=4 (if P_i=2 the original unshifted unary price 1 is already a power). Let
~~~
                 eta_i = max_{u in U_i}|u+1-P_i|.
~~~
If P_i!=P_j and eta_i+eta_j<min(P_i,P_j), the y-visiting alternative cannot occur. Indeed its path lengths t_i,t_j satisfy t_i in U_i,t_j in U_j and D=t_i+t_j+2 is a dyadic. This differs from P_i+P_j by at most eta_i+eta_j; the sum of two distinct powers has distance at least their smaller one from every power. Therefore q_ij=2 for such a pair, or the branch is impossible. In particular singleton unary menus of differing powers in the forest case require distance two between the bases.

If the two actual slot menus are the same A and A contains P-1 for a power P>=2, then q_ij=2 in J is impossible: the two original private slots and that y-avoiding path would close the actual 2P-cycle. For example this price property holds for a true ordinary common type with zero or one total outer interface charge (add the appropriate edge or fresh spacer to the core, with its own strict order license). Thus in that subclass a forest exterior with exact unary menus forces all selected unary powers to agree. These forest statements are conditional geometric restrictions, not claims that the actual H_N exterior is a forest.

## 4. Low-degree bases of a repeated type can be trimmed to unit-lead bases

The issue in applying the two bare tests is that deleting a slot with an identified base may expose a degree-one base. Here the repeated **type** is useful, not as a numerical surrogate for a graph.

Take the actual one-defect minimum H_N (which is 2-connected by the standard minimum comparison), and a bank of k>=3 private nonbare cores all with the same exact core spectrum L, uniform outer bits alpha,beta and common actual receiver y. Distinct bases are legitimate: the actual fixed-power projection of Pass 573 §5 already excludes repeated endpoint pairs for this type. All these are actual slots and their open interiors are private; selected exterior anchors are not open interior sites of other selected slots.

For alpha=1, a full original base loses one unit incidence, exposing at least degree two; at worst drop the single original bivalent base if it occurs. For alpha=0, either its original degree is at least four and deletion exposes degree >=2, or its degree is three and it has exactly one actual exterior edge x_i u_i outside its core. A degree-two base of this kind is the possible unique defect and can be dropped.

Choose a largest of the high-base class and the low degree-three zero-interface class. In the high class nothing needs to be changed. In the low class, extend every actual private slot by the unique exterior unit edge x_i u_i and use u_i as its new base. The old base x_i becomes the actual inward raw pole, with this one real external lead. The new type has alpha'=1, the same beta, and price menu **A'=A+1=L+1+beta**. Verify the potential collisions:

* A low selected base cannot have its unique exterior neighbor equal to another low selected base. If two such vertices are adjacent, each has no other exterior edge outside its own raw slot. Their two slots and their bases have no outside neighbor other than y. As the bank has at least a third distinct base outside this portion, y would be a cutvertex of the actual minimum. This is impossible. This exclusion holds for any two of the original low bases, not just two after thinning.
* A genuine core offers a power in L+1+beta. For beta=0 add the missing pole edge below N (or the existing pole edge offers shifted power 2); for beta=1 append the actual one-bivalent two-edge comparison below N. The strict order of the latter comparison follows here from the presence of the other private nonempty slots and exterior anchors. It is exactly the one- or two-lead power test of Pass 573, not an unproved property of an arbitrary integer menu. If some u_i=y this power is an original cycle through the exterior unit edge x_i-y (or in the price-two case the original raw direct edge would duplicate that very edge), impossible.
* If two different low bases have the same new neighbor u, their two complete extended arms from u to y have the same menu A' and offer the same power. Their open interiors are genuinely disjoint: neither appended edge goes to another chosen low base, and each original core has private open vertices. The same neighbor cannot be inside another selected open slot because that would violate its original two-contact privacy. Thus the two arms would close a true dyadic of twice that power. Impossible.

So the new bases u_i are distinct, off all selected open interiors, and different from y. Within the bank the new open interiors are still disjoint, and the new base has lost only its one physical unit lead when its slot is removed. All new bases consequently expose degree at least two, except possibly the unique original defect (drop that one new arm if needed). Receiver incidences are unchanged. The trimmed bank has removed the degree-one-base problem **without** assuming a switch or shifting a numerical arm off the actual graph.

This argument uses repeated equal A in the collision test. For a bank of different types, each trimmed core still offers some power, so among arms sharing a new neighbor there is at most one per chosen power. This may still allow many records at a neighbor; it is not a constant-fraction distinct-neighbor extraction unless the number of power possibilities is controlled.

## 5. Degree license and quantitative retained classes

After the preceding majority/thinning, let m be the number of remaining distinct bases with individual exterior degree at least two. Their slots still have a uniform receiver bit beta; the original degree of y is at least m(2-beta) from these occurrences alone. Keep any floor(m/2) slots. Assuming m>=4, removal of **any subfamily** of these leaves y with degree at least ceil(m/2)(2-beta)>=2. Since the exterior bases are distinct and all other selected anchors equal y, each base's degree after subfamily removal equals its single-removal degree. Other original vertices still present have lost no incidence. Thus both bare comparisons of §1 and every direct edge comparison of §2 are legal for all relevant subfamilies. This elementary half-selection is separate from the more general balanced transport bank in Pass 573.

The large common-receiver repeated bank in a true minimum consequently either contains an order-linear number of exact unary variation/spread bases or contains an order-linear good bank with the fixed-exterior power-path property. The constant losses are the uniform-bit assumption (a largest bit class if needed), majority of high/low bases, at most a unique defect, half-selection at y, and good/non-good split. It is a concrete alternative at *bounded stopped types* with common receiver, including cases where a direct search for a shifted-submenu replacement core fails.

It is also applicable without equal type when there are already many distinct bases exposing degree at least two and the receiver degree guard can be maintained. It does **not** establish that the superlinear stopped descendants in [dense private descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/dense_private_descent.md) all share such a receiver or that a growing proper two-defect body's entire exterior admits these comparisons. Those are separate coverage questions. The fixed exterior J may still contain paths leaving a bare side through its gate or sparse cut S. Removing the common receiver and the entire selected bank is nevertheless a genuine new localization compared with the earlier pair-removal witnesses.

## 6. Controls and frontier

[check_pass_576.js](check_pass_576.js) constructs and independently enumerates the cycles of 800 synthetic exterior fold/star pairs. There were 120 clean folds, 622 loop and 58 duplicate events, 11 novel clean-fold cycle lengths and 1,491 novel star cycle lengths. All fit the exact pair-or-receiver witness tables with the fold open-path exclusion verified. Among 217 synthetic exteriors satisfying both unary absences at every chosen base, all tiny or dyadic fold witnesses and novel dyadic star witnesses were base-pair witnesses; 48 had both witness types. Separately 180 synthetic low-base configurations exercise trimming (504 retained private path checks), same-neighbor power cycles (60), receiver collisions (36), and the adjacent-low-bases cut (180). [Receipt](check_pass_576.txt). These controls may contain old dyadics and arbitrary degrees, so they check the constructions and length logic, not the existence of a real counterexample.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38 unchanged at start), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4. New progress is that the common-receiver branch no longer requires two realizations of a raw type or an alternate ordinary core: bare replacements and the unary split already force a real fixed-exterior relation in a large class. The outstanding step is to exploit its physical supports simultaneously, or localize them to the qualifying sides while respecting the one-defect degree license. No unrestricted ceiling, verified counterexample or full proof.
