# Removing every small bounded-difference witness at lower scales

Use the actual longest path, fixed true slots and growing comparison hypotheses of [true slot partner](true_slot_partner.md) and [retained labels](retained_labels.md). Write \(L(D)=\log_2(2D)\). Each record i has its original globally private source \(a_i\in A-C\), a distinguished successful long W with both actual labels on P, and a selected main label \(z_i\). Its actual main price including a fixed bare access of length \(f_i\) has dyadic floor \(D_i\to\infty\) uniformly. We assume the following for fixed constants H and j.

* \(f_i=O(L(D_i)^H)\). The individual long arm has a run of any prescribed fixed finite length for all but \(o(m)\) original records, as in [true slot patterns](true_slot_patterns.md). Only a fixed bound on the required run is needed below.
* A record has a bounded list \(Y_i\) of actual retained **off-P** labels in C. It supplies a private physical network \(T_i\) with no P site except \(a_i\), meeting C only in \(Y_i\). Each \(d\in Y_i\) is reached by a chosen simple path from \(a_i\) of cost \(O(L(D_i)^H)\) using no other C site. The networks, options, long accesses and long bodies of different records are disjoint off C. The only C sites used on a main long arm are its ends in C on P. The network may intersect its own long access.
* For each D and d the number of records with \(D_i=D,\ d\in Y_i\) is \(O(L(D)^j)\). No global control on the multiplicity of d is required.

For the applications \(T_i\) consists just of a bare stem and a bounded tree of branches with their rigid incidences to the chosen off-P labels. The original distinguished W was chosen in the footprint before restricting to this list. The network statement also permits more general private supports subject to the same assumptions.

**Conclusion.** For every fixed K and positive integer F, discard \(o(m)\) original records so the following holds simultaneously. At every remaining i there do not exist two simple paths from \(a_i\) to one and the same retained off-P label d, both of cost at most \(L(D_i)^K\), whose costs differ by an integer from 1 to F, in the union
\[
                      \bigcup_{r:\ D_r\le D_i} T_r                 \tag{1}
\]
of remaining networks, avoiding all other P sites. The paths may use several off-P labels internally, may intersect each other, and may finish at a label not on i. They cannot pass through another \(a_r\). Only ordinary simple physical path costs are compared.

The conclusion also holds with \(L(D_r)\le L(D_i)^G\) in (1) for any fixed \(G\ge1\). In that version a witness can use records whose actual dyadic scale is larger than \(D_i\). The proof does not need the deletion order to run only upwards.

## Initial cleaning for arbitrarily strong logarithmic losses

Take the fixed run length at least F on the distinguished arm. By [true slot partner](true_slot_partner.md) preclear the records lacking a partner for ordinary price gaps at their own D. The summable cost is \(O(mL(D)D^{-4/5})\) at D. A partner need not survive in (1). Its only use is to prove an individual spectral property in the original graph.

We also need a count of the ends of constant main-target runs **inside an arbitrary subsequently chosen disjoint class at a single D**, with loss \(O_A(m/L(D)^A)\) for every fixed A. A global \(o(m)\) count before the choice of class would not suffice. We ensure the single-scale estimate as follows.

Write c for the physical central circumference of W, or one in the singleton case, and t for the maximum of its optional leading slot, zero if absent. Use one logical source-to-main-label path with the given access, optional lead, a short central arc and the prescribed exit slot. It has at most \(f_i+c+2\) logical edges, and slot-maximum sum at least t. The paths for all original records are private off P. Apply the positive-part bound (1) in [true slot gate](true_slot_gate.md), permitting repeated targets. The records with
\[
                    t>2L_0(f_i+c+2)
\]
pay at least \(t/(2L_0)\) each out of the total m. On those records t diverges uniformly because \(D_i=O(f_i+t+c^2)\) and \(f_i=O(L(D_i)^H)\). Discard them once globally. On the others \(c\gtrsim\sqrt{D_i}\), since their access length is polylogarithmic.

Let z' be the other actual label. The two spans \(a_i,z'\) and \(z_i,z'\) on P are both \(\gtrsim\sqrt{D_i}\). The latter uses the two distinct inner exit bases and a path between them of length at least \(c/2\) inside the central block. It needs no access. All tips are actual P sites. The singleton case has already disappeared.

Now in any subfamily at D choose one representative per distinct \(z_i\). In the first target count of [true slot partner](true_slot_partner.md) use the fine-bin estimate of [adjacent weak](adjacent_weak.md) at **both** small bins, at fine scale a small constant times \(\sqrt D\), rounding down dyadically. This is valid by the two spans just shown and the privacy of both main tips among representatives. The other-label approaches and sum inequalities are the same as in [true slot partner](true_slot_partner.md). The outer count can take any fixed logarithmic exponent and the light and fine costs save a fixed power of D.

Thus the representatives cost \(O_A(m/L(D)^A)\) at this scale. The overlapping-middle argument of [adjacent weak](adjacent_weak.md) counts all distinct (source bin, target bin, actual target) triples in the subfamily by a constant times the number of representatives plus \(O(mL(D)/D)\). By weakly decreasing target order this bounds its constant-target runs. This proves the required uniform run-end estimate. No individual-site overlay charging \(|C|\) at each D is used.

## References, chosen once

Sort all incidences \((r,d)\) in the list system by the price of their specified direct path from \(a_r\) to d, breaking ties arbitrarily. Scan this list once. If d is unassigned and r has not yet been used as a reference, assign r as the reference for d and reserve r. Remove all reserved records from the active system at cost at most \(|C|\). For every remaining incidence \((r,d)\) the reference at d exists and costs at most its specified price, since r was available at this incidence's turn. Distinct d have distinct reference records. A reference need not itself be available as a record in (1). It is used only for the outside extension.

For a witness in (1) the last edge of either path into d belongs to some remaining record r in its permitted range. Thus both paths may be extended at d to the same reference source \(w=a_{\mathrm{ref}(d)}\) by one reversed direct reference. This costs \(O(L(D_i)^{GH})\), preserving their difference. The reverse path touches C only at d, is private outside C from all active records and misses P until w. Therefore both extended paths are simple. Distinct destination labels give different reference sources, always outside C and distinct from any active sources.

## A scale of witnesses

Process the finitely many scales D in increasing order, always using the current surviving list. A witness at D has one owner i with \(D_i=D\), two paths as in (1), and the common endpoint d. Give it as support the owner and every record contributing an edge to either path. This uses at most \(1+2L(D)^K\) records. Include as points of the support all listed labels of those records, so in particular every off-P label visited on either path is included. Do not add the long targets as points. The endpoint d belongs to the support even if neither path used a terminal of i at its last step.

Choose any maximal family of witnesses at D with **disjoint** supports, disjoint both in record indices and in listed labels. There is at most one per owner. Extend each by its reserved reference. Within this family all short systems are now private off P and have distinct short tips. The main long arms use only their own accesses and W's. They miss every other short system off P since that system uses other records and off-P labels only. An owner's own short choices may intersect its long arm. Reference sources cannot be long targets. We thus have the actual matching geometry, with no bounded multiplicity factor needed in this selected family.

Discard from this *count* those witnesses whose reference source w is in the main target bin. Within an ordered bin pair and constant-target run, an interior owner can compare its short path to each of the two neighboring long arms separately. The long price alone pays both within-bin gaps. The distinct endpoints would force w on opposite sides of the same actual target by the fixed-end reversal test. Hence only run ends qualify, at the single-scale cost just proved, computed inside the maximal disjoint family.

Apply [split prices](split_prices.md) variant 1 to the rest. The extended costs are at most \(L(D)^{1+\max(K,GH)}\) eventually, and one may split into the F possible positive differences. Use the actual long price gaps and the prescribed fixed run, with the fixed-end and bin-width checks in [true slot gate](true_slot_gate.md) and [retained distances](retained_distances.md). Neither choice of path has to be short in logical distance alone. Both actual physical prices have the stated cap. Altogether the size of the maximal family, **including** discarded run ends, is \(O_A(m/L(D)^A)\) for every fixed A.

## Clearing through the specified range

For every witness of that maximal family delete its support records. Also delete every still-active record r in the permitted range \(L(D_r)\le L(D)^G\) whose list meets its support points. A point occurs on at most
\[
                  O\left(\sum_{\ell\le L(D)^G}\ell^j\right)
                     =O(L(D)^{G(j+1)})
\]
such records since the scales are dyadic. The entire deletion costs \(O(L(D)^{K+G(j+1)})\) per witness, with fixed list size. Any witness at D surviving these deletions would have been available and disjoint from the maximal family. This contradicts maximality. Later deletions can create no witness, since (1) only shrinks and all scale and access choices remain unchanged.

Take \(A>K+G(j+1)+2\). Summing over the uniformly diverging dyadic tail proves the claimed \(o(m)\) cost. The same proof allows any fixed number of these tests in succession. In particular only a polylogarithmic price bound is needed on a route to a repeated label through many other retained trees.

## Application to a dense family of small physical trees

The following form makes the large-scale obstruction explicit. Take a connected family on n off-P labels in the cleaned system with more than n records, every record containing three distinct labels as leaf ends of a bare tree of diameter at most a fixed B. Require connectors between any two of its listed labels of cost at most B inside the bare tree off P. Distinct labels are distinct actual points, and the chosen three pair routes have no other labeled sites internally. Assume that on removing a record R of maximum scale, the graph on labels joining pairs in common remaining records is still connected with diameter at most \(T\). In particular there are no isolated labels after removal. This use of a diameter hypothesis is on the label graph, not on the original logical skeleton.

Start at a label \(d_0\) of R. In the union of the **other** bare trees off P take a physical shortest-path tree from \(d_0\) and retain its routes to all other labels. The resulting tree uses at most \(n-1\) records. Indeed each edge of a retained route belongs to a record from which the route next arrives at a label. Until this arrival it cannot change records, because their only common vertices are labels. Each reached label has a unique incoming tree edge, hence charges just one record. All root-label distances are at most \(BT\).

At least one record other than R is unused. For its three chosen labels the physical root distances \(\lambda_u\) satisfy
\[
                      |\lambda_u-\lambda_v|\le t_{uv},
\]
where \(t_{uv}\le B\) is their chosen tree distance there. Equality cannot hold on all three pairs, since three distinct terminal leaves have strictly positive tripod legs, whereas three real coordinates satisfy one degenerate triangle equality. Choose a strict pair with \(\lambda_u\le\lambda_v\). The tree route to v and the tree route to u followed by the unused u,v connection differ by
\[
                          0<\lambda_u+t_{uv}-\lambda_v\le B.
\]

The latter route is simple. The route to u cannot already have met v, as distances strictly increase along it. The unused interior is private. Also \(v\ne d_0\). Prepend to both routes the designated source-to-\(d_0\) access in R. This adds \(O(L(D_R)^H)\), meets the other routes only at \(d_0\) and gives an admissible witness unless
\[
                  L(D_R)^K < O(L(D_R)^H)+B(T+1).
\]
For \(K>H\) this forces \(L(D_R)=O((1+T)^{1/K})\). In particular for any fixed \(T\le(\log(2n))^q\) and prescribed \(\gamma>0\), first choosing \(K>\max(H,q/\gamma)\) yields \(D_R\le \exp((\log n)^\gamma)\) eventually. The assertion does not assert such connectivity or diameter for all systems.
