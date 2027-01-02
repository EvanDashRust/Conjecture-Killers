# An expensive third route gives a geodesic at full price after losses on the two cheaper routes

2 January 2027 UTC. A minimum flow in the logical graph supplies a shortest path in a **physical deletion**. For a packing of marked ears the three-connectivity test needs protection only at the tips and the ends of specified marks. In particular the number of tested pairs can be independent of the lengths of the two underlying rails. The resulting high vertex is paid for on the cheap routes themselves.

## 1. A physical angular test allowing an arbitrary short competitor

Use X and the hypotheses of [the forest calculation](shared_port_forest.md#1-statement). Take any actual Y, and a geodesic P of length M in \(X-Y\). Assume its ends have a connection B in X of length d, without requiring that the ends see Y. Put \(b=|Y|\). Suppose for some fixed \(\epsilon>0\),
\[
                       M\ge(1+b+d+z)n^\epsilon .                \tag{1}
\]
Then for each fixed k the [activated arm conclusion](shared_port_forest.md#1-statement) holds on P toward Y. In particular a transversal of these arm supports off Y requires \(\gtrsim_k M\) vertices. There are \(\gtrsim_k M\) distinct final neighbors and \(\gtrsim_k M/r_0\) choices disjoint outside Y, where \(r_0=n^{o(1)}\) is the short arm parameter for k. Thus
\[
        M\le (1+b+d+z)n^{o(1)}+
                       O_k\left(\sum_{y\in Y}\deg_X y\right) .    \tag{2}
\]
In the second term one may charge only actual incidences from true activated arms.

Here is the modification of [the sampling argument](shared_port_forest.md#2-sampling-the-branches). Take just P as the minimum tree between its two ends. Away from the two end margins each site u is within \(10(T+1)\) of Y, or can reach a site of B in \(X-Y\) at cost through \(10(T+1)\). Otherwise the centered arc taking \(2\lceil T\rceil\) steps each way is geodesic in X. Compare with the walk around the two P flanks and B, erasing loops. A T-approach to a flank in the deletion contradicts geodesicity. Any T-approach meeting Y or ending on B would already pass one of the two distance tests.

For one B site, the positions on P close to it in the deletion occupy an interval of diameter at most \(20(T+1)\). In the sampling at spacing \(H=\lceil n^{\epsilon/2}\rceil\), at most \(d+1\) samples therefore need be skipped besides the end margins. Use only chunks joining **originally consecutive** samples both retained, at loss \(O((d+1)H)=o(M)\). All remaining steps of [the cycle selection and hitting proof](shared_port_forest.md#3-why-many-small-blocks-must-lack-a-local-change) apply. They use the whole tree for the terminal contacts of the local wave. They do not require every long piece to have its own exterior joining path. This proves (1)'s assertion, whence (2) by the two possible sizes of M relative to its first term.

One can also restrict all the starts to any prescribed one of a bounded number of subarcs of P of length \(\gtrsim M\). Run the construction on that subarc alone, retaining all of P as terminals in the wave. Even a list of \(o(M/H)\) separate retained subarcs of total length \(\gtrsim M\) suffices by charging their end margins.

## 2. A path equal to its own distance

In a finite graph with positive integral edge prices take two distinct nonadjacent terminals a,b. Suppose p internally vertex-disjoint a,b paths exist, \(p\ge2\). Let \(m_j\) be the minimum total price at rank j, charging one use of an edge its price. Choose an optimal \((p-1)\)-family with union B. There is a set S of nonterminal sites of B and one path Q such that
\[
             \boxed{\quad |Q|_{\rm price}=d_{G-S}(a,b)
                  \ge m_p/p,\qquad S\cap V(Q)=\varnothing .\quad} \tag{3}
\]
In particular \(|S|\le m_{p-1}\). The conclusion uses neither degree bounds nor an ambient comparison.

Split nonterminal vertices into gates of capacity one and cost zero. Give ordinary arcs their edge costs and unlimited capacity, using both directions except that a has no entrance and b no departure. Take a shortest residual augmentation from B as in [the marginal certificate](expander_short_fans.md#2-a-length-certificate). Let the residual potential difference from a to b be \(C=m_p-m_{p-1}\), and define \(\lambda_v\) as the positive part of the potential increase across gate v. The potential is feasible by absence of negative residual cycles, including after augmenting along tight arcs. Thus \(\lambda_v>0\) requires v to be used by B, since a free gate has its forward arc present before augmentation. Any such gate is still used after augmentation, since its reverse arc was not tight.

Adding \(\lambda_v\) to the price of using v therefore gives the following two properties.

1. Every a,b path costs at least C at the augmented prices, by summing the potential inequalities.
2. Each of the p new paths costs exactly C at those prices. Indeed a used ordinary arc has both directions of the residual test by its unlimited capacity, and a used unit gate has nonnegative potential increase. The integral flow decomposes into paths without any positive-price circulation by optimality. The terminals are nonadjacent, so every path uses a gate.

Choose Q longest by original price among the p paths. Delete just the positive-delay sites not in Q. Any remaining simple path pays total added price at most \(\sum_{v\in Q}\lambda_v\). Its original price is at least \(C-\sum_{v\in Q}\lambda_v\), exactly the price of Q. This proves (3).

For a direct application to X, use unit edge prices and let \(m_1=d_X(a,b)\). At \(\Delta(X)=n^{o(1)}\), (2)–(3) give
\[
                 m_p\le p(1+m_{p-1}+z)n^{o(1)}.
\]
In particular a fixed feasible rank has total price \(n^{o(1)}\) whenever \(m_1,z=n^{o(1)}\). For arbitrary degree, if \(m_p/p\ge (1+m_{p-1}+z)n^\epsilon\), then (1) forces a set of sites on the particular cheap family B receiving \(\gtrsim_k m_p/(p r_0)\) independent short-arm supports off their final sites in aggregate. The count of final neighbors before greedy thinning is \(\gtrsim_k m_p/p\). The same proof works for a weighted auxiliary graph whenever its deletions preserve the tested true distances as verified below.

## 3. Only the marked anchors need three disjoint repairs

In a simple 3-connected graph T with marker e mark some nonmarker edges. Assume every simple path between the ends of e in \(T-e\) of at most U edges has fewer than k marks, \(k\ge2\). Give the edges of T any positive integral prices at most R. The hypothesis with U concerns **edge count**, and will only be used after obtaining an upper bound on the total edge count of a support.

Let P be a simple path of m edges between the marker ends, omitting e. Let
\[
        l=12k+1,\qquad b_*=4l,\qquad
        A=\left\lfloor U/(100 b_*^2)\right\rfloor,\qquad
                         m+(l+2)t\le U/10.
\]
Take \(A\ge1\), and suppose P has at least \(k(l^2+2)\) pairwise vertex-disjoint marked ears through t edges, as defined in [the short marked-return test](radial_affordable_ears.md#1-statement-on-the-unweighted-skeleton). A chord outside P may be an ear.

Then there are two nonadjacent sites a,b of T at which two internally disjoint paths have total price at most \(R(m+lt)\), but **all three-path families have total price greater than A**.

Indeed the closed P spans of the ears cannot contain k mutually disjoint intervals. Otherwise make those replacements on the single terminal route. Fewer than k P positions therefore hit all intervals by the greedy interval rule. At some one of those positions at least \(l^2\) ears have tips strictly to either side, dropping any ear with an endpoint there. In the two orders of the tips choose l increasing or decreasing, by the elementary monotone subsequence bound. Their two rail portions and these l ears give a 2-connected graph J with at most \(m+lt\) edges. The first and last ears make a cycle and the others are ears on its two rails. There is one simple path crossing all l by alternating rails, using the intervals between successive tips on the rail where each join occurs.

In J designate all ear tips and both ends of one marked edge on each selected ear. This set B has at most \(b_*\) sites. If every nonadjacent pair of B had three internally disjoint paths in T of total price through A, add one such family per pair to J. The resulting support has at most
\[
                       m+lt+\binom{b_*}{2} A
\]
edges. Deleting any two sites of this support leaves the surviving B sites together since each pair has either a direct edge or a surviving path. No disjointness across pairs is needed.

As in [the torso construction](radial_affordable_ears.md#2-a-short-2-connected-part-with-many-marked-ears), reduce to a 3-connected simple torso on a superset of B. Discard hanging parts at one joint, and at a separating pair retain the side containing the surviving B sites and suppress a discarded component to a bypass edge if needed. Current B edges are kept in preference to any inserted edge. A path between B sites projects to a simple path in the torso by reading surviving visits. Every excursion through a discarded part uses both distinct contacts. In particular the former alternating path keeps every designated marked edge. Take its ends at the first and last ear tips. In the other direction each simple torso cycle lifts to a simple support cycle by undoing the bypasses in reverse order, keeping the designated edges intact.

By [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) some cycle covers at least \(4l/10\) designated edges. Lift it. If e occurs, open there. If there are at least two P visits, use the extreme visits in P order and the better of the two cycle arcs. If there is just one P visit, keep it and approach the cycle from a tip on another selected ear with its designated edge retained, avoiding the one P visit. If there are no P visits use two such ears. The approaches stop at first contact. Their interiors miss both the cycle and P and they give different contacts by disjointness of all tips and ears. Use the arc carrying more marks. These are precisely the [single-route extensions](radial_affordable_ears.md#3-paying-for-the-marked-path-or-producing-the-deletion). At least k marked edges survive, with total length at most
\[
                  2m+(l+2)t+\binom{b_*}{2}A<U ,
\]
a contradiction. Thus one of the designated pairs has the claimed three-path failure. Its two cheap paths follow from 2-connectivity of J before any repairs. The key feature for a large value of m is that only \(O(k^2)\) pairs were tested.

## 4. A full-price application to an exposed rigid opening

Use the setting of [the affordable rigid extraction](radial_affordable_rigid.md#1-statement) with fixed \(a_0>0,\ D\ge n^{a_0}\), \(k=n^{o(1)}\), its narrow list assumption, and a small fixed \(0<\eta<1\) for the extraction. Use a rigid occurrence in which all nonmarker links have the indicated private physical expansions. Thus \(R=n^{o(1)}\) bounds their least prices, the real bare price is one, and the terminal route test holds at
\[
                  U=\lfloor D/(4R)\rfloor,\qquad
                         m\le D^{1-\eta}.
\]
The marker prices only the external return. Also assume X has the ambient inputs of §1 and \(z=n^{o(1)}\). Use a genuine two-contact occurrence with its two poles of degree at most two **inside the occurrence**. This holds for the actual ordinary bodies of strict order. The occurrence has a real exterior return by the extraction hypotheses. Its least exterior price is at most s. Indeed the parity of incidences from one pole into the occurrence is nonzero on a cycle using the return. A short generator witnessing it must cross the occurrence from pole to pole and return outside. Increase R to cover s and decrease U accordingly if necessary, retaining the marker route bound at m.

Let \(t\ge1\) satisfy \(m+lt\le D^{1-\eta+o(1)}\). If there is a packing of at least \(k((12k+1)^2+2)\) disjoint marked P ears through t on this route, use §3 with each edge at its least physical price, including that exterior price. Then §2 with \(p=3\) gives two actual anchors a,b and a set S of T sites with the following properties.

* S lies on a union of two internally disjoint minimum-total-price a,b routes. Thus the total price of this support and the size of S are both at most \(R(m+lt)\le D^{1-\eta+o(1)}\).
* In \(X-S\) the two anchors have finite distance at least \(A/3\ge D^{1-o(1)}\).

For the second property use the equality of weighted T distances and physical distances between surviving skeleton sites in this deletion. Every simple T path in \(T-S\) lifts by independent minimum choices including the marker if used. Conversely a physical path in \(X-S\) projects by its successive visits to T. Any move between different visits lies within one true expansion or is an exterior return between the two poles, so its price is at least the assigned minimum. This also verifies that the small union in the first property lifts to true routes used for the metric comparison.

Consequently, for every fixed k' the same short support contains actual internal sites of the occurrence receiving in total at least
\[
                          D^{1-o(1)}
\]
short arms with \(k'\) private unit choices each, with all supports disjoint away from the final sites. At least one internal site has degree \(D^{\eta-o(1)}\) or greater. The order need not be compared to the size of a logical first failure. We apply §1 with \(Y=S\) to the lifted geodesic. The ratio in (1) has a fixed power margin, since the original distance is at most \(R(m+lt)\). A marker use in the geodesic costs at most R. Deleting the two poles from that path and omitting any exterior portion leaves at most three internal portions, one of which has length comparable to the whole. Restrict the sampled starts to this one as in §1. At most two arms can pass through a pole internally by disjointness. At each pole at most two more can end there directly from the occurrence by its stipulated degree. All other supports are internal except possibly unused sites of a private open network. If such an unused part touches a pole, discard its arm also, costing at most two further arms by support disjointness. This proves the assertion wholly inside the occurrence. No auxiliary gate or torso edge has been counted as an activation.

In particular under a subpower maximum degree on the occurrence's internal sites the entire packing has size \(O(k^3)\). At unrestricted degree, the second test gives a geodesic at nearly the **full D scale** in the deletion of sites supported on the two shorter paths. The deletion cost can grow as \(D^{1-\eta+o(1)}\). This differs from [the two-site test](radial_affordable_ears.md#5-actual-returns-on-the-exposed-skeleton), which retains its advantage for a bounded number of deleted sites. Neither test bounds the number of incidences at a single high deleted label.

## 5. A square-root degree at every narrow ordinary opening

Assume all inputs of the [affordable rigid extraction](radial_affordable_rigid.md#1-statement), §4 above, and the bare [short approaches and stopped augmentations](radial_affordable_sparse.md#2-many-separate-approaches-to-marked-links). The volume bound on moving deletions in that note is unnecessary here. Thus we start with an ordinary true two-contact open test of strict closed order below N with a real exterior bypass. At a cap \(D\ge n^{a_0}\) for fixed \(a_0>0\), assume the maximum proper price is at least D and the proper list through D has no interval of width \(k=n^{o(1)}\). We may increase k to at least two.

Then there is an **internal** physical site of the test of degree at least
\[
                      \boxed{\qquad D^{1/2-o(1)} .\qquad}         \tag{4}
\]
In particular if every internal degree is at most \(D^{1/2-\epsilon}\) for fixed \(\epsilon>0\), the low list has an interval of polynomial width in D, in the uniform sequence sense. To see this last formulation, failure of every fixed power at growing order would itself yield a subsequence of subpower widths. No explicit exponent of this forced width is claimed.

Use the rigid extraction at \(\eta=1/2\), with
\[
             m\asymp D^{1/2},\qquad
             t=\left\lfloor m/(10^6 k^4\ln(2n))\right\rfloor,
             \qquad j_*=k((12k+1)^2+2).
\]
There are three cases.

1. If \(j_*\) disjoint marked P ears of cost through \(3t\) exist in the logical graph, use §4, replacing t there by \(3t\). Only \(m+O(kt)=O(m)\) of the two rails and chosen ears has to be paid at link costs through R. Thus (4) follows. This allows t polynomial, since its uses in §§3–4 were only in \(R(m+3lt)\) and the explicit budget for the tested route.
2. Otherwise take a maximal disjoint packing of marked ears through t. Include **all their sites** in Q, together with the two marker ends and the ends of the fewer than k marked P edges, padding to at least three sites. Then \(|Q|=O(j_* t+k)=o(m)\), and Q meets all marked P ears through t. Use [the sparse argument §§2–4](radial_affordable_sparse.md#2-many-separate-approaches-to-marked-links). If a single repair there fails, there is a genuine site v of T off the two marker ends and a pair of actual sites joined in X through \(O(R+\ln(2n))\) edges, at finite distance \(\gtrsim t/\ln(2n)\) after deleting v. Use (2) with \(Y=\{v\}\) to get (4). The failed price is already \(D^{1/2-o(1)}\).
3. In the remaining case there are \(\Omega(m)\) actual marked arms in T from different P sites outside Q, ending in Q, of logical cost at most t. The open parts miss all of P and Q and are pairwise disjoint. Here we can first work in T before the sparse proof's final lift. The number of **different occupied Q sites** is only \(O(j_*+k)\), irrespective of the lengths of the packing ears.

For the last assertion we need count only the interiors of the packed ears. At each such occupied site take just one arriving arm. In order along each ear pair the first two occupied internal sites, the next two, and so forth. For each pair connect its two arms by the intervening portion of that packed ear. These give marked P ears through \(3t\), with all endpoints different. Their open parts miss P because only the internal portions of the old ears were used. Distinct new ears are disjoint since every incoming arm misses all packing interiors before its final point, all new starts are outside Q, and the paired joining portions are disjoint even at their ends. Fewer than \(j_*\) such pairs are possible by case 1. Losing one unused site per packing ear and the \(O(j_*+k)\) remaining marks of Q proves the assertion.

Consequently some terminal of the arm family receives \(D^{1/2-o(1)}\) different actual contacts. Indeed distinct arms to the same site use different last logical edges, which lift independently at true prices to different final physical incidences within the occurrence. The two marker poles can account for at most four contacts in all. This proves (4) in the last case as well. Only individual tests were used at repeated receiving sites.

The proof gives a further distinction. In case 1 a total of \(D^{1-o(1)}\) independent short-arm supports off their final sites are required, landing on \(D^{1/2+o(1)}\) or fewer actual sites. In case 2 a single internal deleted site receives the arms of §1 at a possibly smaller scale. Case 3 gives true marked arms through logical cost t and actual cost \(tR\), without claiming the stronger subpower upper bound on each such price. In all three cases the high site is strictly inside the original open test. Across a disjoint family of those tests these sites must be different, even if the original terminal labels coincide. This does not exclude the high-degree case of the unrestricted problem.

[Checks](shared_rank_three_check.py) and [receipt](shared_rank_three_check.txt) exhaust small disjoint path families and test the residual support and price exponents.
