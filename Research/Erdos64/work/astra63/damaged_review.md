# Independent audit of the damaged two-pole argument

I checked the three accompanying notes damaged_margin.md, damaged_ends.md and damaged_fourport.md against the core decomposition, interval transfer and physical route comparisons. **I find the conditional theorem justified, including high-degree terminals, bivalent interior sites in arbitrary positions, and unbounded numbers of arms.** The main inputs retained are ordinary_margin.md, the unmarked strict transfer and the physical detour results behind it, including their computational dependencies. This is an audit of the new deductions, without replaying the earlier searches or certifying the whole binary hierarchy anew.

## Pruning, geometry and induction

* Minimize order and then size among violations for fixed parameters. The full case follows by convex interpolation of the additive three and the ordinary strict slope. Thus the violation has \(z\ge1\), no terminal edge, and \(\lambda d>Kz\). In particular the private-piece bound with \(j\le z/2\) contradicts a violation if the two terminals disconnect the graph. Both terminals are incident with every such component. The one-deletion test within a piece plus its contact edge uses only the original 2-connectivity.
* Each pruned arm has its own interior with all incident edges retained. In bundling, a discarded component with no mark would strand its physical contents after one deletion. Bundling one color with a previous arm of that color at the pivot preserves distinct interiors and keeps all terminal incidences. The retained sides have at least two distinct marks because one would separate the original terminals. Every new mark has at least one actual arm, so at a disjoint-mark 2-connected core it is already of full degree in X. Deleting an arm at a core site of degree at least three on a side of size at least three leaves two independent terminal links, preserves core and total 2-connectivity, and cannot increase z. Even deleting only one edge is a strict improvement in the order/size induction.
* A private chain of u ordinary and v damaged nonbridge blocks has at most \(u+v+1+h\) bridges with h consecutive-bridge junctions. For J damaged nonbridge interiors, \(J+h\le j,\ v\le J\). Every nonbridge test is on the actual block with its two chain ends. Its other degrees are retained. Summing gives the stated bound
\[
 B+1-\lambda m\ge (3/2-\delta)u-KJ-(1+\delta)(v+h)-\delta.
\]
In particular the ordinary nonbare gain is at least one for \(\delta\le1/4\). With no nonbridge and no damage the only possibility is one edge. The same computation at a fixed slightly larger slope gives (b) in damaged_ends.md. The case of two leaf ends adjacent to the same damaged site needs no special stripping.
* With one common mark x, take the same i,j in a leaf interior away from x in both orders. Both colors occur there by the one-deletion property. For one block use i,j off x and a two-fan. The orders cost at least \(p+m,r+m\) respectively, with \(p+r=m+Z_{xx}\le m\). Their upper estimates together use four distinct arms, so the strict contradiction for \(p+r>0\) follows. At a cut of the disjoint core, the two-leaf argument of fixed_chart.md needs only the one-deletion property. The fixed selection and complementary charts otherwise apply as written. The two selected traversals have distinct starting and ending arms in sum, and the sum of endpoint Z values is at most the smaller proper matching cost A. No nonnegative individual Z assumption is needed.
* Use the auxiliary source and sink only for ordering. The open-side partition of pair_pockets.md works without a protected cap. Physical disjoint intervals have 2-connected cap, connected cap after deleting either whole interface, and no other interface separator of size at most two, by disjoint_core.md. Overlap geometry uses no internal degree assumption. Each internal vertex of a private run between listed steps retains all its incidences, even if it was introduced and then dropped as a pair member within the run. Charge the whole rail once, as in paid_rails.md. A site staying on an interface can be uncharged. A rung is a single listed resource even at the common pair of two larger ends. An extreme two-mark pair can start or finish with the raw arms alone. All proper pieces in which the induction is invoked omit at least one original terminal or, in the disconnected case, another nonempty component.

## Damaged disjoint and active transfer

The reduction to \(z=o(A)\) in damaged_fourport.md is valid. After a common translation let the top unrestricted input be h, the bottom clean input \(-h\), and write the analogous output values \(C+k,C-k\). The four actual extension choices bound all four terms in (2) by \(C=(S'_0-S_0)/2\). In particular no positivity assumption on the raw physical error enters this reduction. For \(z\ge1\) outside the resulting large-A, small-damage regime, \(A=O(z)\), and extending any top unrestricted prefix cleanly to either output gives \(\min F'\ge\max U\). The sum of both spreads is bounded by the raw increment. Taking the correction constant large enough thus pays for V as well. For \(z=0\) the bounded integer strictness with the I and O indicators is needed. It is included in the payment-through-gaps section of geodesic_poles.md.

I checked where the scaled arguments of geodesic_poles.md use internal degree.

1. The exact private loss \(1+\lfloor3z/2\rfloor\) follows from site_deficit.md on nonbridge blocks and the bridge count. In the three-contact proof a recursive child omits its junction and inherits the surviving incidences. On termination at most two disjoint private interiors need charging. The contact maxima, mixed-region bounds and near-equality estimates then cost \(o(A)\), including the two separate maximizations in a route through the middle contact. The two approaches in such a route have distinct chain attachments and cannot revisit a private interior.
2. The metric foot bound requires no degree comparison. For the untouched-interval argument weighted_crossing.md (10) is applied to one W at a time with all its P labels. No multiplication by the number of W occurs. On the retained finite section of the path one pays the total original damage on the path and surviving components once, plus at most three deficit units per further loss site. This remains valid with unbounded degrees. The same check works with the one or two unused ports included as labels in the balanced and rigid cases. In particular the endpoint repair for \(y=b\) in geodesic_poles.md is present and uses only metric rigidity.
3. With no chart omission the chain and mixed/private attachments use the physical cap. In the multiple-mixed and single-mixed comparisons the final connected subgraphs have at most the original z low sites plus a bounded number of new possible low contacts. The argument imposing \(M\ge2\) in the single mixed case therefore still holds in scaled units. All the positive-width strip contradictions have uniform error \(o(A)\) by a violating-subsequence argument.
4. In an active step the first limiting fact in pole_transport.md uses the scaled three-contact estimate. For the second, writing k for the initial aw length up to a z attachment and q for the shortest approach, \(1\le k+q,\ B\ge k+2q-o(1)\) and \(P\ge k\) plus the remaining length force \(k+q=1+o(1)\), negligible remaining length and \(q=1-P+o(1)\) under \(B+P=2+o(1)\). Joining this short zw route to any aw route and using the g difference proves aw rigidity if P stays positive. The rigid-channel bound then contradicts \(Q\le2+o(1)\). For the third fact, the crude unscaled detour bound is \(N\ge2|g_z-g_w|-O(1+z)\), since the only further low sites are the three ports. This is enough both for divergent scaled prices and for the limit when \(z=o(D)\).
5. The inequalities \(x\le\widehat E,\ j+l\le2D+\widehat E\) follow from \(j\ge x+\min(B,P),\ l\ge\min(B,Q)\). With \(z\ge1\), \(\mathcal E+6z\ge 6z-\lfloor3z/2\rfloor-2\ge2z\) and this new error controls \(\widehat E\). The incoming spread may be arbitrarily large. The crude V estimate still holds since either \(u=t\), when \(B\le l\), or \(s=t\), when \(Q\le l,\ P\le Q+B\) and \(B\le j+l\). The latter uses \(j=x+B\) or \(t\le j\). Thus the same subsequence proof of (A) applies. There is no need for an exact zero classification at a damaged step.

I would simply ignore damaged rungs as in the synthesis. This discards at most two indicator units per such rung, keeps V fixed, and breaks a string. Only the unmarked zero-error strings use exact active classifications, the nonbare rung lower bound, and the square exclusions between unit rungs. These arguments depend solely on the interiors in their string. Damage at an interface need not be charged as interior damage.

## Larger disjoint end

This is the part where a bound on the number of marks would have been particularly problematic. The translation before rescaling is essential. Write tildes for the translated costs. Then
\[
 \widetilde F_x=Z,\qquad \max\widetilde U=(\lambda-1)Z+\lambda P+E_0,
 \qquad \widetilde B_i\ge-\lambda r_i-(K+O(1))j_i-O(1).
\]
Thus \(E_0\ge (2-\lambda)Z-\lambda P\). Failure of a uniform bound (d) permits \(\delta\downarrow0,\ K\to\infty,\ T\to\infty\) with \(\limsup(E_0+1.1Kz)/T\le0\), and \(z=o(T)\). No bound on \(R/T\) is needed. Each traversal under discussion has length \(O(T)\) before normalization since its appended arm has translated long cost bounded below by \(-O(T)\). All coordinates after division by T are bounded, including individual translated maxima used in the chart comparisons.

For distinct c,d the scaled order \(x,d,w,c\) yields \(2r_d-r_c+\xi\le E_0+D_c\) and hence
\[
 Z+r_d\le S_d\le Z+r_c+E_0+D_c+D_d-\xi.
\]
Likewise \(S_c\le P+r_d+E_0+D_c+D_d-\xi'\) in the opposite order. In each \(E_0+D_c+D_d\le-.1D\). In particular when equality of the r values is forced, these inequalities force \(D=E_0=0\), and \(r_d=r_c=0\) follows from the first comparison and \(r_i\ge-D_i\).

The trimmed graph J of \(E-w\) retains all x-to-mark paths. A discarded contact has only its attachment and w as external contacts, so the scaled \(Q\ge2k\) holds with the total damage, independently of the inductive slope. Replacing it by either extreme in a zero-excess order costs no other legs. Distinct w contacts cannot use a common off-J component as this would repeat its unique attachment.

* Two leaves away from x supply both orders with every chosen pair of leaf marks. Thus all such leaf marks are rigid. When x lies inside the only other leaf, the construction of weighted_first.md gives the selected \(x,d,w,c\), including the case where both contacts of an existing chart lie in the opposite leaf. The two-fan at the opposite contact and the reflected order give \(r_d-r_c\ge t+Q-2k+.1D\). Combined with \(r_d-r_c\le-.1D\) this forces equality.
* For one block use the x,d route through c to get \(S_d\ge Z+r_c\). This forces \(\xi=D=E_0=0\). A contact of that chart at \(h\ne x\) has k zero after scaling. An x,c route through h then gives \(S_c\ge P+r_c\), so the opposite order supplies \(r_c\le r_d\) as required.
* Every site lies on an x-to-rigid-leaf-mark route, or an x-to-d route in the single block. For arbitrary i the prefix gives \(Z+r_i\le Z\). Thus **all** r values vanish, and extending by each long arm proves \(B_i-\lambda a_i=o(T)\) uniformly. Subsequences with varying marks can be used throughout. The selected opposite order gives \(P\ge Z\). The zero-cost contact into a leaf away from x, or the single-block contact just used, gives \(P\le Z\). The normalization therefore yields \(P=Z>0\).

In the regime \(R/T\ge c>0\), every arm has length at least \(cT-o(T)\) at minimum. The strictly larger undamaged slope (b) would violate uniform arm rigidity. Hence **each** arm has internal damage and there are at most z marks. In E alone all marks can consequently be counted as \(o(T)\) additional exceptions. If \(R/T\to0\), all arm extrema are \(o(T)\). Keep all arms with s protected, and only w as the other protected site. After deleting s a given arm has just its one core attachment. This introduces no extra simple x,d route. It also retains the physical degrees, even when the number of marks is arbitrarily large.

In both regimes every interior third-strip foot is distinct from x,d. A component reaching such a foot cannot meet the open d arm after s,d are removed. The legs from d to w and w to c, with the c arm if present, have at most two connected interiors after deleting L and the protected sites. Discard any W they touch. Each costs \(o(T)\) feet, so \(\Omega(T)\) remain. For a surviving W, all L,L prices follow by substitution. All L,s prices, if present, follow from the clean bounds by prefixing from x. A w,L passage ending at y extends via the L suffix and d arm, giving the lower price y for \(y\ne x\) and upper price \(O(T)\) for all y, including x by the unrestricted bound. At x the lower bound is zero. For \(R/T\) large the upper bound uses \(U_w-B_d\), cancelling the common \(\lambda R\). Every w,s passage is clean to w and has the asserted bounds. Thus weighted_crossing.md (10) has all its hypotheses including the linear bound on the number of labels and on **all** proper pair prices.

A missing bin above \(2Z/3\) and to the left of the strip exists for w-carrying components outside one exception, by the four-bin reversal. With w absent choose one on the right, except possibly for one further component. Without w neither L,L nor L,s can furnish the required doubled price. With w a witness w,s yields a price at least \(4Z\) by the fixed first two legs, and a witness w,y yields at least \(3y+Z>3Z\) by the prefix and the retained w,c leg. Both avoid the discarded intersections for any varying y, including \(y=d\). These contradict the translated upper bound \(3Z\). I find no need for bounded arm multiplicity, bounded terminal degree or simultaneous disjointness between two different chosen orders.

## Shared larger end and final accounting

With only a shared in \(\{a,w\}\), the far-side incidence and core degree two give the initial bridge at a in \(E-w\). With at least two further marks its outermost marked block has \(u\ne a\). The hanging contact from \(v\ne u\) to w, if nonbare, has no interior mark and is a proper inductive piece disjoint from the selected arm interiors. The three witness formulas still work for \(i=v\), a bridge block, and a nontrivial source arm at a. The prices can be nonnegative integer lower bounds by truncation and rounding. The contact is only charged once in the second comparison by \(2Q\ge\lambda q+q-e_q\). For the last two comparisons the stated convex combination gives at least
\[
 (.8-.1\lambda)p+(1-.1\lambda)h+.9q+(.1-\delta)r
     -.9e_a-1.1e_i-e_q.
\]
This dominates the claimed gain and error. The estimate \(U_w-F_w\le(1+\lambda)(p+h)+e_i\) is sufficient. Where both exits are marked, just the two separate arms suffice.

A useful presentation change would be to state explicitly in (c) the simultaneous estimate
\[
               \max_i(U_i-F_i)\le C(H_0+Kz+1).
\]
It follows from the spread bound and (d) in the disjoint case and the displayed discrepancy in the shared case. It is used at the **right** join and would not follow from just a lower bound on V. The current proof establishes it already.

The O-to-I gap comparison is an integer inequality in the actual rail maxima, with no positivity of their surpluses needed. For propagation at slope \(\lambda\) its contribution from a moving rail is \(B+1-\lambda m\) besides the short slack and integer error. The disjoint and active short movements cost respectively \(\delta A,\delta D\). A bare rail costs \(\delta\). The corrected V bound pays all these after choosing first \(\alpha\) and then \(\delta<c\alpha\). Each nonbare moving rail is either ordinary, paying at least one, or contains its own damage unit. The corrections on the damaged open steps cost an absolute constant times \(z_0\), independent of K. In the final join
\[
 \sum U_f+\sum F_R=S_f+S_R+\gamma_f-\theta_R
\]
is valid by two separate concatenations at equal interface sites. The alternate two concatenations give \(S_f+S_R\) even if the preferred unrestricted sites coincide. Since \(V_f\le1.1\gamma_f\), the join pays the positive output V cost once \(\alpha\) is small. The final coefficient \(1.2+C\alpha\) can be fixed below \(1.5\) before choosing K. The factor two on the left and disjoint charging of \(z_L,z_R,z_0,z_1\) absorb the remaining additive constant since \(z\ge1\). Any empty chain or only one private gap obeys the same bound.

In a general connected graph the terminal chain may lose degrees at its junctions. Each such newly deficient site is paid by a distinct low site in a deleted component, by the one-defect argument of site_deficit.md. With u undamaged and v damaged nonbridge blocks and a counting the leaf terminals and consecutive-bridge junctions, the bridge count is at most \(u+v-1+a\) including the all-bridge case. If J sums internal block losses then \(v\le J,\ J+a\le k\). This gives the stated connected extension.

## Optional sharpening

By convex combination with two_spare_detour.md and spare_detour.md, for every fixed \(\epsilon>0\) the two-connected conclusion can be put in the form
\[
                b\ge(2+\eta_\epsilon)d-(1+\epsilon)z
\]
for some \(\eta_\epsilon>0\). Indeed \(1+\lfloor3z/4\rfloor\le z\) for \(z\ge2\), and the one-spare case is stronger. The chorded hexagon at \(z=2,d=3,b=4\) precludes coefficient exactly one at a positive slope increment. Similarly the connected extension and site_deficit.md imply
\[
             b\ge(2+\eta'_\epsilon)d+1-\lfloor3k/2\rfloor-\epsilon k
\]
after reducing the slope increment, handling k zero separately by the two ordinary estimates. These improve the coefficient only at the expense of the unknown slope.
