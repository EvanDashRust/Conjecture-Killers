# The first bounded region is exact, and the first outward branching test

30 December 2026 UTC. Written extension of [the two-end bound](two_bounded_ends.md). At **any** fixed old crossing price, either end can be taken exact, at the stated cost in the stopping matching. We then exclude disjoint third arms of arbitrary lengths at the forward pole when the two old legs have gcd a power of two. This includes any fixed dyadic crossing price, with no prescribed two-adic valuation at that pole.

## 1. Exactness

Use \(m,d,V_j\) and all separation, damage and domain conventions of [the first prefix bound](power_prefix_bounds.md). Take price p fixed, at least four. Use the first end x of an old x,y path of p edges of span at least d. We have a label set H of size \(O(m/V_{26})\) and a bounded first two-pole region from x to an old position t strictly after the first inner site, outside \(o(m/V_{45})\) losses by [one turn](one_turn_correction.md#3-transfer-to-a-long-first-core). Put a equal to its length on the old path and \(b=p-a\). We can assume \(b>0\) by [the full bounded fold](power_prefix_bounds.md#4-from-large-restorations-to-large-cores). All through lengths in its bare core E are bounded. The original H labels are folded to one point only in individual tests.

Use the menu M of **all** x,t prices in E plus b, including p. Set \(g=\gcd(2p,\{l-p:l\in M\})\), \(q=2^{\nu_2(g)}\). The [short station theorem](station_price_gcd.md) at separation \(V_{28}\) excludes any compatible pair of actual station prices modulo g, apart from \(O(m/V_{31})\) losses. All powers, menus and approaches used here have fixed bounds. At \(g=1,2\) the same-side test always works. At \(g>2\), if the E piece has [a clean offer](direct_window_powers.md#1-a-clean-piece), use its own through passage and append the fixed old suffix. The power c on that offer at position i supplies \(c+i,c-i\) as signed residues modulo g because the whole crossing has price p modulo g. This includes an offer at x or t, with the possible extra tip permitted. Their sum \(2c\) is divisible by q and recurs at arbitrarily high powers modulo g. These are legitimate options at real H labels, of bounded cost, even when the used restoration is inside an unused alternative of E.

Thus except for the indicated losses there is no offer. Every internal bivalent is served by its complete restoration, all in the successful fold. The clean lemma proves **all x,t passages cost exactly a**. This argument works for other bounded private two-terminal sections with the same full stars and a fixed exterior on the old crossing too, using the position i measured from the actual x. In particular g for the one-section test is now \(2p\). The exactness assertion at x uses no assumption on the other end.

## 2. A signed test for three routes

In [one-foot projection](one_foot_signed.md#1-statement) use ordinary tripods with legs a,b,c. No particular leg needs to be a power when \(\gcd(a,b,c)\) is a power of two, allowing one.

To verify it, the three pair prices \(u,v,w\) may be given in the role order of the cited proof. The three extension increments modulo W are \(2u,2v,u+v+w\). Their integer combinations give \(u+v-w,u+w-v,v+w-u\), twice the three legs. Under the indicated hypothesis they therefore generate every residue on the odd part of W. The same conclusion applies when just the prices **modulo W** agree on the chosen classes. No selected price is replaced with a signed value in the graph. The three extensions, including the two disjoint turns in the shared passive bin, use the physical paths of that proof. This is the only arithmetic hypothesis in that projection. It gives the same long-tripod bound of [§5 there](one_foot_signed.md#5-a-longest-rail-consequence-even-at-disparate-prices) because the subsequent ordering tests require only the lengths of the long pairs.

## 3. A third path leaving t

Take a subfamily of §1 for which there is in each record an additional bare path of length c from t to a third site v of A, with no other rail visit. The third path misses H and the entire old return and first open region apart from t. Require the joint supports of the different records, including the additional paths, disjoint except at their true H endpoints. All contacts are in the original comparison domain. Suppose \(\gcd(a,b,c)\) is a power of two. In particular this is automatic for p a power of two since \(a+b=p\).

Then the count of this subfamily is \(o(m/V_{36})\). The geometry of a record is a genuine tripod with center t. The available extra prices of its x,t wing will be used at its ends only. We do not need c bounded.

Set
\[
                 W=\lfloor V_{29}\rfloor,\quad
                 B=\lfloor V_{31}\rfloor,\quad T=V_{33}.
\]
At \(c\ge T\) the cheapest pair is x,y, its span is at least d, and its separation at true prices is at least T or crosses a protected break. The long test of §2, with \(R=T\), gives \(O(n T^{-.0005}\log(2n))=o(m/V_{36})\), where \(n=m\log^{O(1)}m\) bounds path prices. As in [the long signed proof](long_bare_stations.md#2-a-long-signed-tripod) the logarithm condition holds since \(\log n=T^{o(1)}\) and the ratio of bin scale to multiplicity cap is at least \(\sqrt T\). There is no other use of a fixed-power lower bound in the cited longest-rail proof.

For \(c<T\), suppose there are at least \(m/V_{35}\) records. Partition bare sections into W-site pieces, discarding incomplete ends and pieces containing H. There are \(O(m^{1-\xi})\) breaks for some fixed positive \(\xi\), and
\[
                  W(1+m^{1-\xi}+|H|)=o(m/V_{35}).
\]
Within each remaining piece take complete B-site bins, losing also \(O(n B/W)\) sites. The x,y pieces are different, and one of these two pieces contains neither of the other contacts. Take its end as the active role, keeping a common choice across records by thinning. Keep a common a,b,c and take one coordinate residue in each bin **for each role** modulo \(2p\), choosing uniformly and independently. This costs a factor \(O_p(T)\) in total, as p is fixed. Color the W-pieces so the active contact is on red, both other contacts on blue, losing at most a factor eight by expectation. We retain at least \(m/T^2\) records. The two passive contacts, when in the same bin, can have different prescribed residues.

Call a pair of distinct B-bins heavy if it sees more than \(B^{3/4}\) records together. If a foot is separated from both others in bin name and neither of its pairs is heavy, use the one-foot test of §2 with size \(2B\), splitting into a bounded number of role cases. This costs \(O(nB^{-.00025})=o(m/T^2)\). If the two blue bins agree, the red-blue pair is now heavy. For three different bins at least two pairs are heavy. The heavy degree is at most \(2B^{1/4}\), by contact disjointness. There are at most \(O((n/B)B^{1/2})\) different bin triples, counting a shared blue bin as a repeated name. All triples of multiplicity below 300 together cost \(o(m/T^2)\).

Greedily keep disjoint bin triples. Each retained triple accounts for at most \(3B\) records. This gives \(\Omega(m/(BT^2))\) triples. Inside each take a list of five or more in matching order on all three roles after possibly reversing each role independently. This follows by applying the monotone subsequence lemma twice as in [the three-rail argument](three_rail_caps.md#2-a-saving-as-a-function-of-the-shortest-separation). When two roles are in one physical bin their coordinates are still compared separately. In fact only a five-term list with middle positions in both passive orders will be needed.

## 4. What one red turn can vary

Write I,J,K for the three roles, I active. Write \(u,v',w\) for their IJ, IK and JK prices respectively. Use all the following simple options over the two ends of the I bin, always leaving all other red bins untouched. Measure gains from the straight red traversal along this bin.

1. Go straight, or use two IJ crossings with their intervening J interval. Use also the two IK version. The gcd of all changes divides both \(2u\) and \(2v'\), by adding two neighboring pair gains and subtracting the extreme one on a monotone triple.
2. Use an IJ crossing, a JK crossing and a KI crossing in three distinct records. Join the J contacts and the K contacts in their respective bins. The order along the active bin is immaterial, since the whole detour can be reversed. If J and K share a bin, choose the middle record of the five for JK. When its J contact is earlier than its K contact, choose a J contact strictly earlier still on another record and a K contact strictly later still on a third record. At least two candidates for each are available because the middle record is middle on each role. Reverse these inequalities if the middle contacts occur in reverse order. The two required turns then have disjoint closed intervals in the real bin.

All rail changes on the second detour are multiples of \(2p\) since within each role the contact residues are equal. Thus its gain equals \(u+v'+w\) modulo \(2p\). One of u and \(v'\) is p, so the gcd divides \(2p\) by the first test. Consequently the positive gcd g of all these gains together with zero divides
\[
                2\gcd(a,b,c),\qquad\text{in particular}\qquad
                                 g\mid 2a .                     \tag{1}
\]
The gains are bounded in absolute value by \(10B\). They cannot all vanish because of the two-rung identity. Keep one common g and sign of an available nonzero gain at a constant loss depending on p. All the changes used for the gcd remain available. In particular no short-gap divisibility is assumed between the **different** roles in a shared blue bin.

## 5. The two ends of a red interval

In each retained triple take the middle record as a marker in the active order. For purposes of this paragraph first think of x as the reference role. Let X and Y denote the true x-to-H and t-to-H menus in the full bounded wing, allowing the visit to its other pole. Put
\[
                               S=X\cup(a+Y)\pmod g .
\]
By [the full folded lemma](folded_residues.md#1-a-finite-folded-lemma) at the two poles x,t, the signed set modulo \(2a\) has a sum equal to a recurring high power residue there. Indeed a is its only through price by §1. Project to g by (1). The two options can be prescribed in two **different** marker records. To arrange this keep one common pair of roles and costs and prescription of residues by thinning at bounded loss. If a bounded core admits many restorations, only the costs and roles matter, and each used path is just one genuine choice. There is no requirement that the true labels of different markers agree.

Here are the endpoint layouts, permitting both arms of that test. A left endpoint is to be followed by the red interval toward the right. The right endpoint uses the reflected prescriptions.

* If I is x, an X option is direct at the marked x. A Y option uses a **different** spare crossing from an x site strictly to the right of the marker to its own y, the blue turn to the marker's y, then b steps of the marked suffix to t and the Y arm. The actual traversal toward H is being described. The red interval starts at that spare site, so a visit of the marked x by the Y arm is outside it. The cost \(p+b+Y\) equals \(a+Y\bmod g\).
* If I is y, a Y option uses the b steps to t then the arm, possibly visiting the marked x in blue. Its cost \(b+Y\) equals \(p+a+Y\bmod g\). For an X option take the different spare crossing starting farther right on the red interval, the blue turn from its x site to the marked x, and the X arm. This costs \(p+X\bmod g\).

The red displacements and blue turns contribute zero modulo g by coordinate thinning. In the latter orientation both endpoint sets acquire the shift p and the sum is unchanged. Outside the red marker bin only its own reserved blue bins and record material are used. A t visit by an X option creates no second use of the suffix. The endpoint corrections from the original marker coordinates have magnitude \(O_p(B)\), including the costs of the bounded arms.

Finish exactly as in [the heavy station argument](station_projection.md#4-larger-multiplicities-in-arbitrary-order). There are \(\gtrsim m/(WB^2)\) red pieces with \(W/B^3\) or more markers after taking one marker coordinate residue modulo \(2p\) in each. On the red interval between markers i and j, the intermediate gain sets yield all changes \(\sigma g u\) for \(C_p B^2\le u\le (j-i)/4\) once the gap is sufficiently large. Here \(\sigma\) is the retained sign. This uses \(O_p(B)\) intermediate marks for normalized interpolation and then the selected nonzero option on each remaining mark to extend the progression by overlap. Different sets use disjoint full bin triples.

The same entropy test at dyadic \(2R\) between \(W^{1/3}\) and \(W^{2/3}\) applies since \(\log W\gg(\log B)^2\). Require R in the indicated dyadic class modulo g, whose exponent spacing is bounded. It gives a pair of markers whose red displacement is \(R-\sigma t'\) with \(e\le t'\le 3e,\ e\asymp R/B^{10}\), and rank separation \(\gtrsim R/B^3\). Choose the two indicated endpoint roles. The required residual has magnitude \(t'+O_p(B)\), sign \(\sigma\), and is divisible by g. This fits the progression and produces a real power opening. Its only possible coincidence is at the two endpoint labels, which would already give a dyadic cycle. Across red pieces the openings are disjoint off H, so their number is \(O(|H|\log m)\), impossible. This proves §3.

## 6. Meaning of the restriction

For a fixed dyadic p this rules out arbitrary-length third links **at the forward pole** retaining the prescribed a- and b-legs. More generally it works for arbitrary fixed p if \(\gcd(a,b)\) is a power of two, or if the third length removes every common odd prime. The forward pole was allowed anywhere in the old crossing. An unprotected approach crossing through a different site of the old b-leg can change the actual center, so the statement is not an unrestricted rank bound at t. In particular one cannot transfer the two-pole station lemma to just a path with missing interior incidences. The [finite checks](check_forward_triples.py) and [receipt](check_forward_triples.txt) exercise the three-link gcd, shared-bin turns and endpoint phases. The limiting and comparison arguments are written.
