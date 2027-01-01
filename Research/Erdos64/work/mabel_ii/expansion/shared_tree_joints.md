# A shared boundary bill even when the width block loses its joints

1 January 2027 UTC. This extends [the linear carrier budget](shared_tree_carriers.md) at a common width scale. Individual pieces need not be 2-connected, and may even be disconnected. New losses on restricting to a large-width block are paid by **real** hanging arms. The main additional input for these arms is the [localized variable-link test](shared_variable_roots.md).

## 1. Statement

In a simple dyadic-free graph X of order \(n\le2N\) take actual labels Y and physical subgraphs \(F_i\) with disjoint private parts \(V(F_i)-Y\), and with no edge between labels. No induced or connectivity requirement is made on the tests. Let \(h\ge3\), \(L=\ln(2h)\) and fix C. Assume
\[
    1+\operatorname{tw}(F_i)\ge h,\qquad
    |F_i|\le C h^{2+\eta},\qquad
    d_i\le C h ,
\]
where \(d_i\) counts sites below degree three inside that test and \(\eta\) is the exponent of [terminal majority](expander_terminal_majority.md). Let \(e_i\) be its low count off Y. Write t for the number of tests, \(H=th\), \(E=\sum e_i\). Under the dependencies stated below,
\[
               \boxed{\qquad H\ll_C (|Y|+E)L+1 .\qquad}    \tag{1}
\]
For genuine closures of disjoint open regions off Y with all private stars full, this gives \(t\ll_C (1+|Y|L)/h\). A lower count \(t\gtrsim n/h^2\) at a growing h would force \(\Omega(n/(h L))\) **distinct** exterior labels, even if a single actual label can be used in many different closures. When the tests themselves are 2-connected, [the earlier proof](shared_tree_carriers.md) removes the logarithmic loss and allows different scales.

Besides the terminal-majority and common-name inputs of that note, use the [guarded damaged slope](shared_margin_damage.md#1-statement), [terminal count](../../astra63/linear_terminal_unbounded.md), [one spare unit](../../astra63/spare_unit.md), [bounded pole order at fixed maximum](radial_uniform_logical.md#1-a-hereditary-class-with-no-minimum-order-parameter), [uneven interpolation](../../astra63/uneven_sumsets.md) and the cited variable-link test. All coefficients here are unevaluated.

## 2. Concentrate on the block without retaining its hanging volume

Consider a sequence contradicting (1). Then \(H\to\infty\),
\[
                |Y|L=o(H),\qquad E L=o(H).
\]
We have \(h\to\infty\). At bounded h each test with \(e_i=0\) has bounded order and a nonempty private part. For large N, fold the label incidences in any private component, dropping a sole exterior incidence if necessary. The strict comparison forces a power opening between distinct labels. This gives \(O_C(|Y|)\) such tests at fixed h as in [the projection count](shared_tree_carriers.md#3-extract-the-small-majority-graphs-before-counting). At bounded N the order of X and hence the number of tests are bounded.

Take a nonbridge block \(K_i\) attaining the width. Its low count is at most \(d_i+4\). Indeed each newly low joint has a private hanging group off the block containing a low site of \(F_i\), or at least \(N-1\) vertices by restoring that joint and possibly pruning a leaf. The groups at distinct joints are disjoint. Apply the [width-to-terminal criterion](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals) with \(\lfloor h/3\rfloor\) sites in \(K_i\), then terminal majority. There is \(Q_i\subseteq V(K_i)\) of order \(O_C(h/L^5)\) and a component \(P_i\) of \(K_i-Q_i\) of order \(\Theta_C(h)\), containing \(\Omega_C(h)\) sites low in the **original \(K_i\)**. The smaller graph on \(P_i\cup Q_i\) has bag size \(\Omega_C(h)\) by the same terminal centroid argument. It therefore has \(\Omega_C(h)\) private vertices since all its private sites together with one label at a time suffice for bags. Set
\[
       A_i=P_i-Y,\qquad A=\bigcup_i A_i,\qquad
       Z=Y\cup\bigcup_i Q_i .
\]
Then \(|A|\asymp_C H,\ |Z|=o(H/L)\). The core graph on A for this proof is the **edge union** of the \(K_i[A_i]\), ignoring any other X edges. Likewise all later assembled graphs keep just the indicated test edges.

This core has
\[
                              q=o(H/L)                          \tag{2}
\]
connected components. Within one test the components on \(A_i\) cannot become joined off Z by going through the rest of \(F_i\), since any part off \(K_i\) meeting it has just one attachment and \(Q_i\) was removed. Across tests all remaining private parts are disjoint. Thus it suffices to count the components off Z in the edge union of all tests. We obtain \(O(|Z|+E)\) by ordering, without summing over powers.

Here are details to justify the order license. Each \(F_i\) has at least \(h-1\) private sites by the same bag construction, so \(H\le 2n\le4N\) and \(|Y|=o(N)\). If t stays bounded then each \(d_i\le E+|Y|=o(h)\) and \(K_i\) has at most \(d_i+4=o(h)\) low sites, contradicting the \(\Omega_C(h)\) lower count inside \(P_i\) already proved. Thus we may assume \(t\to\infty\). Discarding at most eight tests of private order at least \(N/4\) loses \(o(H)\) in the target counts. Make this discard before choosing the \(K_i\), throughout the rest of the proof, and use the same notation on the retained list. Greedily group the remaining tests into a bounded number of batches with summed private order at most \(N/2\) per batch. In each batch the union including Y has order strictly below N. At infinite N keep all tests together.

Take a 2-degeneracy ordering of the edge union in one batch by the strict comparison. In any component off Z without a private low site the earliest vertex has at least three neighbors in the union. Thus it has an earlier neighbor in Z. Each Z site has at most two later neighbors and therefore pays for at most two components. The remaining components cost at most E across batches. This gives (2), even though a large actual high receiver can meet many components.

## 3. One real arm at each private low joint

At each \(x\in A_i\) low in \(K_i\), set it aside if low already in \(F_i\). Otherwise its block degree is exactly two and at least one incidence is missing. If some edge from x to a label outside \(K_i\) exists, restore one such edge. Its label is used only for this x among the direct restorations in this test, by the single-attachment property. All other x have a missing edge to a private site. Take the component \(T_x\) at that site in \(F_i-(V(K_i)\cup Y)\). Its only possible exits are x and true labels outside \(K_i\). Different such components are disjoint, and their sets of actual label exits within i are disjoint. Discard the request at x if \(T_x\) contains a private low site or if \(|T_x|+2\ge N\). There are at most \(E+O(1)\) such requests, using disjointness inside X.

Fold just the label exits of \(T_x\) onto one new y, retaining all incidences to x and all internal edges. There is at least one label incidence, since otherwise restoring x alone and pruning a leaf if needed contradicts N. A duplicate or a new dyadic gives a proper power path between actual Y labels, possibly through x, at one of \(O(L)\) prices. All such requests together cost \(O(|Y|L)\), by the same projection with x private even when it occurs on a witness. Set these failures aside.

The successful fold is simple, connected, dyadic-free and of order below N. Every open site has degree at least three there. Both x and y have positive degree at most two. Indeed a degree at least three at one end would permit the one-defect comparison after possibly pruning the other end as a leaf. Its maximum terminal price \(p_x\) exceeds two. Otherwise all paths use just the same middle site by square exclusion. Any other open vertices would hang there behind a sole joint, impossible by strict comparison. A middle site alone cannot have full degree.

Choose a maximum witness and restore the **actual last label** \(y_x\) used. Use only the incidences to that particular label, keeping x and all of \(T_x\). Its maximum is still \(p_x\), and at most one label incidence has been omitted. This real arm has a unit pair. Indeed with at most one internal bivalent, a hanging part off its terminal chain must contain that bivalent, so the chain has at most one internal loss counting the possible joint. A nonbridge block gives the [one-spare unit](../../astra63/real_star_cover.md#4-small-sets-with-one-other-contact), and bridges alone would give length at most two. Let \(M_x\) be this true terminal menu with minimum \(a_x\). There are absolute \(c>0,D_0\) such that, whenever \(p_x\ge D_0\),
\[
              |M_x|-1\ge c p_x,\qquad p_x-2a_x\ge c p_x.     \tag{3}
\]
Use the terminal count and (1) of the damaged slope at this real order below N. There are at most two terminal leaves and one internal loss. The uniformity requirement here concerns just these small-loss arms.

At fixed \(p_x\le D\) the **whole order** of \(T_x\) is bounded in terms of D. Use the successful folded graph, whose maximum was exactly \(p_x\). It has no hanging piece off its terminal chain by strict comparison. Each nonbridge block has two bivalent contacts and all other sites full, so has bounded order by the fixed-price ordinary test cited in §1. There are at most D blocks, including the bridges. No bound polynomial in D is used.

## 4. Tightness on the smaller core scale

At a dyadic scale \(D\ge D_0\) consider requests with \(D\le p_x<2D\). In each component of the core choose a maximal set of sites at mutual distances greater than \(\lfloor cD/20\rfloor\), and grow simultaneous shortest-path trees from them. These give disjoint bins of diameter at most \(cD/10\) with
\[
                           O_C(H/D+q)
\]
bins in all. Indeed each center owns the ball of radius \(\lfloor cD/50\rfloor\) about it, containing \(\Omega(D)\) sites unless the whole component is smaller. Increase \(D_0\) if necessary.

Join the bin of each x to the label \(y_x\) by that request. This incidence graph is simple, since labels are distinct inside one test. Every simple incidence cycle lifts to one simple physical cycle with all the arm choices independent. The different bin visits are private tree paths, and the arms avoid all other core sites and all labels except their indicated end. For an incidence cycle with j links the sum of the fixed bin tolls is at most \(jcD/20\). Each arm has gcd one after translation, and the sum of cardinalities minus one is at least \(c jD\) by (3). Uneven interpolation on the actual independent menus loses \(O_c(D)\) at each endpoint of their summed span, since the total width is at most \(2jD\). For j above a fixed constant the resulting integer interval ends above twice its beginning by (3), a forbidden dyadic. Thus the incidence graph has bounded circumference and \(O_C(H/D+q+|Y|)\) edges, by taking a longest-path endpoint in each subgraph.

Summing over dyadic scales at or above a fixed large D, using (2) and \(p_x\le C h^{2+\eta}+1\), gives
\[
            \#\{x:p_x\ge D\}\ll_C H/D+L(q+|Y|)
                                =O_C(H/D)+o(H).               \tag{4}
\]
Together with the bounded folded order at each fixed price, this is tightness of all the successful groups on scale H. A bound on their **mean** order has not been deduced.

## 5. Remove the variable arms, then charge real labels

Form the graph on A, Z and all successful \(T_x\). Keep the \(K_i\) portions on \(P_i\cup Q_i\), the direct restorations and each successful group with **all** its original exterior incidences. Outside Z only \(o(H)\) core sites can be low, namely the set-aside requests. Every attached site is full. The variable assignment at x uses one fixed exit as in §3, although the other actual incidence is kept for the degree test. The \(T_x\) have at most two edges into their root x and meet the rest only at that root and labels. No two different requests in one core component use the same assigned label. Thus (4) and [the localized variable-link theorem](shared_variable_roots.md) show that the total number of successful groups is \(o(H)\).

Now omit all the \(T_x\) again. The remaining graph J has order \(\Theta_C(H)\) and actual low count \(o(H)\). Each low site of \(K_i\) in \(P_i\), apart from \(o(H)\) exceptions in total, was either a true label in \(P_i\) or had one restored direct edge to a label outside \(K_i\). In both cases it provides a pair (component of \(J-Z\), adjacent label). A true label in \(P_i\) has a private neighbor there by connectedness and the absence of edges among labels. Different direct restorations within the test use different labels outside the block, and components off Z lie in one test only. Hence there are \(\Omega_C(H)\) distinct pairs. The [qualitative name bound](shared_tree_carriers.md#2-what-the-common-name-bound-needs) gives \(o(H)\), a contradiction.

The scale and the two size payments in this argument are separate. Every single temporary fold was below N. The limit in §5 is rooted on actual core sites, so it does not charge the volume of an arbitrarily large hanging branch as though it were a bounded arm. The later application of the common-name estimate is at the measured order of J **after** omitting the groups. No contraction of a hanging branch was used to infer a simple cycle.

The [finite controls](shared_tree_joints_check.py) and [receipt](shared_tree_joints_check.txt) exercise block attachment, component accounting, nearest-center trees and the disjoint geodesic mass bound. They are separate from the compactness arguments, the asymptotic inputs and the one-defect comparisons.
