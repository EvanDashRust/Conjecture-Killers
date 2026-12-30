# Eliminating two-step bare returns at the stopping ratio

30 December 2026 UTC. Written argument using the [signed price-tail extension](two_role_projection.md), [three-rail caps](three_rail_caps.md), [the negative progression](negative_turn_bank.md) and [the paid five-rung test](paid_five_windows.md). The two uses of an exit from a rung interior have **different requirements**. Its unit step may come from a wire of arbitrary price. In the later donor sweep one can choose a different route and even a different true label.

## 1. Claim and scales

Take the stopping path A, logical domain and common preliminary cut of [polynomial span §1](far_bare_returns.md#1-result-and-placement). Use the genuine exterior reservation there. All returns under consideration avoid the preliminary cut, marker ends, protected contacts and any additional fixed-power-small deletion. All comparisons are within this original setting. In particular the one-defect minimum N is infinite in the growing denial, and a fixed donor exists. No size bound for a folded arm in terms of the rank scale is assumed.

For every fixed \(0<a<1\), put
\[
             d=2^{(\log_2 m)^a},\qquad
             D(t)=2^{(\log_2 d)^t},\qquad
             F=D(10^{-40}).
\]
Then a vertex-disjoint family of **bare** returns \(x_i u_i y_i\) of length two, with both tips on A at logical span at least d, has size less than \(m/F\) eventually. The interiors are off A. The claim needs no prescribed third edge or free label at \(u_i\).

Suppose to the contrary that we have \(k\ge m/F\) such records. We will use
\[
   Q=D(10^{-25}),\qquad R=D(10^{-28}),\qquad D_0=D(10^{-31}),
   \qquad F_0=2^{(\log_2 D_0)^{10^{-8}}},\qquad
   T=\lfloor F_0^{1/4}\rfloor .
\]
In particular \(F_0=D(10^{-39})\), and T dominates every fixed power of F and of \(\log m\). All these scales are subpower in m. Integer rounding makes no difference.

Use [the first inner-site rank](first_bare_rung.md#1-the-geometry-and-rank-test) at the centers \(u_i\). Its value must be less than \(m/R\). Otherwise obtain \(\Omega(m/R)\) genuinely disjoint bare tripods with **both** original unit legs. In detail, thin the linkage to avoid other retained records' three vertices, at constant loss by the bounded-outdegree conflict count. Of the three disjoint approaches at an index at least one misses \(x_i,y_i\). Restart it at \(u_i\) if visited, or prepend the edge from \(u_i\) to its start otherwise. Pairing with an original unit leg shows it is bare, since the preliminary cut is already imposed. Stop at first A contact.

When the third leg costs at most Q, [all short unit tripods](three_rail_caps.md#4-all-short-unit-tripods-with-a-far-pair) at separation d give \(o(m/R)\) of them. The cutoff there \(D(10^{-23})\) dominates Q and R. Otherwise the cheapest pair may be taken to be \(x_i,y_i\), and the maximum is at least Q. Use [the one-foot estimate §5](one_foot_signed.md#5-a-longest-rail-consequence-even-at-disparate-prices) as in [the stopping proof](stopping_ratio.md#2-three-possible-outcomes). Its logarithm requirement holds with the size ratio at least \(\sqrt Q\) and ambient costs polynomial in m. On unprotected rail intervals the score separation is at least the logical separation. Thus this costs \(O(mQ^{-.0005}\log^{O(1)}m)=o(m/R)\) as well.

By [the low-rank cut and individual folds](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces) we may take labels H including the old cut, with
\[
                             |H|=O(m/R),
\]
and discard \(O((m/R)\log m)=o(k)\) records, with fixed-power-small terms absorbed. The second separator in that proof is now \(y_i\) itself. The component \(U_i\) of \(u_i\) after removing \(H,x_i,y_i\) misses A and has exactly \(x_i,y_i\) as outside neighbors off H. It also sees H by original 3-connectivity. The U's are nonadjacent and their supports are private outside H. Keep the interior, both tips and every incident slot, with no edges between contacts. In each retained record the individual fold of H to z is simple and dyadic-free. At a nonzero stop discard the boundedly many records incident to the old outside contacts, using the at most four boundary incidences. Thus an actual exit to H used below stays inside the permitted domain in that case.

All proper \(x_i,y_i\) passages through \(U_i\) are bare. Write \(p_i\) for their true maximum. When discussing one record omit indices.

## 2. Two independent uses of a wire

An arm starts at u and ends at an actual H site. It uses only U with its full internal and label slots, no x or y. In particular it misses every other retained rung, and has no H visit other than its end. A path ending at z in an individual fold unfolds using the true endpoint of its last incidence.

Here are two sufficient conditions on such records.

* A fixed arm of cost at most \(F_0\) suffices by [negative progression §6](negative_turn_bank.md#6-arbitrary-short-costs-at-the-center).
* Otherwise it suffices to have the following **two separate tests**. First, at one fixed actual label there are two arms differing in price by one. Second, for each integer \(s\gg T\), \(s\le m\), there is an arm of true length
\[
                        P-\sigma,\qquad
             s/2\le \sigma\le C s,\qquad P\text{ dyadic},       \tag{1}
\]
where C is an absolute constant. Its label need not be the one used in the first test.

Each such family costs \(O(m/F_0)=o(k)\). Here the first condition uses \(D_0\) as the separation parameter and \(R^{1/2}\) as the inverse label fraction. Indeed \(2\cdot10^{-31}<10^{-28}\), giving the required logarithm inequality. For the second condition take \(D_0\) for the separation parameter in [paid five-rung windows](paid_five_windows.md). We have \(|H|\le m/D_0^2\).

We spell out the transfer for the second condition, since these need not be direct incident slots. Use only the two-foot case of that argument. At preparation register the fixed unit labels and discard rare labels off A as there. On the one pierced pattern use only the first test, from the fourth center. If the label is not on A, continue by the unit wire of a second record with the same label and then its edge to its first foot, exactly as there. For this second wire only one realization is needed. All interiors miss both working rails and every other record. The four prices in the pierced layout use one fixed label and have width \(O(D_0)\) independently of the common wire cost. The remaining disjoint patterns use no wires. Only a terminal price test is being made, with the same outside qualifications as in the pierced argument.

Subsequently, in the ordered case, use only (1). Its s at the selected angular parent is of order the parent length, at least a constant times \(V^{1/10}\), where the smaller possible V in that proof is \(2^{(\log_2 D_0)^{1/1000}}\) up to rounding. Thus \(s\gg T\), and \(s\le m\). Use these new true arm prices for the power and parity tags. The actual endpoints are in H, which was excluded from both bins **before** either test. There is no need to use the second wire at a repeated label in this argument. The choice of the right rail provides the correction by two modulo four in [the two finishes](paid_five_windows.md#5-an-endpoint-on-the-other-rail-changes-the-residue). Each resulting opening uses just its two true endpoints and has no interior H site. This proves the stated transfer.

### A donor with one spare

Suppose a route from u to z has a bare prefix of length at most \(2T\), followed by a private connected physical subgraph between the last prefix vertex and z. Within this subgraph the two terminals have degree at least one, and every other vertex has degree at least three with at most one additional bivalent. The subgraph is simple and dyadic-free. It stays off the prefix before its terminal and avoids x,y. This gives either the short condition or (1).

Indeed a terminal distance at most four suffices for the short condition. Otherwise prune terminal leaves, moving each terminal inward as necessary. At most three edges in total need be pruned. After either initial leaf deletion a new terminal can be a leaf only if the inward neighbor was the one additional bivalent. The prunings cannot meet by the distance assumption. The remaining graph has two terminals of degree at least two and at most one other bivalent. Use s fixed donor copies with a unit joining edge at each interface as in [the one-spare end test](ordered_donor_turns.md#3-an-individual-end-arm-allowing-one-extra-bivalent). The forced dyadic uses the entire series, and the non-original part of its price lies between \(2s\) and \((v+1)s\) for fixed donor order v. Restoring the actual pruned leads and the prefix costs at most \(2T+3\). This gives (1) after increasing C. The donor copies themselves occur only in the comparison.

## 3. The unit arm or a short arm

First consider the records in which U and all incident slots, including those to the labels, are bare. Keep their union in the original graph without folding. Mark all their tips and all H sites in this graph. Every unmarked site retains its full logical completion star, with the same actual bare edges. Hence [embedded loss](embedded_loss.md#linear-order-from-a-vertex-boundary-of-three) gives
\[
                 \sum_{\text{these records}}|U_i|=O(k+|H|+1).
\]
In particular only \(o(k)\) records have \(|U_i|>T\). All others have an arm of price at most T, using connectivity of U and any one H incidence. This is the first condition in §2.

In every other record choose a genuine nonbare slot anywhere among the kept edges. There is a simple logical path from u using that slot and meeting the exterior \(x,y,H\) only at its final site. To see this, identify these exterior sites temporarily to a root and simplify parallel incidences only for the connectivity test. The graph stays connected on deleting the root since U is connected. Every component remaining after deleting one internal vertex has an exterior incidence by original 3-connectivity. Thus this graph is 2-connected if \(|U|\ge2\), so every edge occurs on some path between u and the root. One can prescribe the original incidence on the final edge. For a single u this conclusion is direct.

If the endpoint were x or y, one could prepend the edge to u from the opposite tip. This would make a proper A-return outside H using the nonbare slot, contrary to the preliminary cut. The endpoint is therefore a true H label. Keep the other slot choices fixed and take a [unit change](unit_passage.md#two-terminal-consequence) in the chosen slot. This proves the first of the two tests of §2. Only the change, not the entire arm, has to be short here.

## 4. When the through maximum is small

Suppose \(p<T\). Let K be the through core of U with x and y, that is, the union of the proper x,y paths. Every incidence from either tip into U belongs to K by connectivity of U. Any component outside K in U attaches to it at just one joint by the [return-core lemma](r2.md#the-return-core-and-a-separator-lemma). Its joint is internal, and it sees H by original 3-connectivity.

Every internal site v of K can be reached from u inside U by a bare path of length at most \(2p\). Take a proper x,y path through v. Approach its open interior from u in U up to first contact. This approach has length at most p, since the edge xu, the approach, and the suffix from that contact to y form a proper return. In particular its edges are bare. Continue to v on the chosen path in either direction.

Reach either the base of a direct H incidence on K or the joint of a hanging component with an H incidence. This gives a prefix as in §2, allowed to be trivial. In the first case append the full slot. In the second use the entire hanging component with that joint and its H incidences folded to z. The retained open interior is full. In both cases the donor test applies. A direct bare final step of course gives the short arm instead. This handles all records of small maximum without asking for a particular signed relation.

## 5. The large maximum and the local alternatives

Assume \(p\ge T\). We need either a donor test at u or four genuine through paths at x,y obeying
\[
                         p_1-p_2+p_3-p_4=2 .                   \tag{2}
\]
All paths here are in the original two-tip interior, without any use of a label. The fixed-label arm of §3 remains separately available. The arm and the passages need not coexist within one record.

A direct incidence from u to H is handled by its whole slot. Otherwise choose a neighbor of u in \(U-u\), which exists by its full degree and the two tip edges. Let C be its component there. Consider which of x,y have edges into C. In every donor construction below retain the full slots of all indicated edges. In every use of a connected region with only two indicated outside sites, its genuine internal vertices must also see H if otherwise those two sites would separate it in the original completion. There are always other sites outside, since the records under consideration come from a matching growing without bound.

### Neither tip

C sees H and has no other outside sites except u and H. Keep C with u and its incidences to z. This is a donor test with no spare.

### Exactly one tip

Say C meets x but not y. It sees H. Every incidence to x and u belongs to a proper x,u path through C. They are all bare since these paths extend by uy to proper x,y returns.

If there is just one incidence to x, keep C with u and z, omitting x and its single edge. There is at most one new bivalent, at the inner neighbor of x. The donor test at u applies even if u is now a leaf. In particular a donor approach may use the inner neighbor of x, but never x itself.

Otherwise form K from all simple x,u paths through C **and the actual edge xu**. This is 2-connected. After a deletion every surviving site of a defining path can reach one of its surviving ends, and the edge joins the ends when both remain. Its degree at x is at least three, and that at u at least two. At any internal bivalent of K, either there is an incidence to H or a side attached only at this bivalent and seeing H. Indeed all edges from x and u into C already belong to K. Use one such full decoration per bivalent. Those decorations are disjoint outside z and meet K only at their own bases.

There cannot be three or more such bivalents. Restoring their decorations would make z full as well, giving in the successful fold a dyadic-free graph with at most one bivalent, namely u. Thus [the two-spare step](fixed_two_spare_step.md) in the square-free block K gives two x,u prices differing by one or two. Append uy to each. This gives (2), repeating a unit change twice or using a zero second difference with a two-unit change.

### Both tips

Let K be the bare x,y through core using just C and the two contacts, in particular omitting u. If u has a neighbor v in the open part of K, take a proper x,y passage of K through v. Write i and j for its lengths up to v and after v. The edge uv is bare since it is on a proper return. Four actual x,y prices are
\[
                               i+2,\quad 2,\quad j+2,\quad i+j .
\]
They satisfy (2). This is a signed identity on options, not four simultaneous traversals. No bound on the size of i or j is needed.

Otherwise take the component L of \(C-V(K)\) containing the chosen neighbor of u. It has exactly one joint v in K. This joint is neither x nor y because every incidence to either of them in C is already on the through core. The only other possible outside contacts of L are u and H. In particular L sees H. Retain L with u, v and z, keeping only edges incident to L in this construction. If v has at least two inward incidences, keep v as the possible extra bivalent. If it is a leaf, prune v, leaving at most one extra bivalent at its former neighbor in L. In either case the donor test at u applies with a **zero** initial prefix. The joint v is strictly off both rails and can be used in the actual arm. This avoids the need to estimate an initial distance to a particular nonbare decoration.

## 6. Counting

Every record handled by (2) can take its actual longest x,y return as the designated return, at price p. It and all four alternatives lie in the private support of the record, avoiding H. [The signed price tail](two_role_projection.md#2-transferring-the-adjustable-price-tail) bounds their count by
\[
                       O(mT^{-\xi}\log^{O(1)}m)=o(k)
\]
for a fixed \(\xi>0\) from the stopping setup. This applies to all the signed cases together.

The remaining records have either the short arm or both independent tests of §2. Their count is \(o(k)\) by that section. Together with the initial discards this contradicts the assumed k, proving the claim.

In particular, when selecting the [strong ratio scales](ratio_windows.md#6-a-stronger-scale-comparison), one may take a positive exponent strictly below \(10^{-40}\) and discard all genuine returns of length one and two at the selected scale. This statement alone does not eliminate longer bare returns or prove a numerical circumference bound.

The [local controls](check_two_step_return.py) and [receipt](check_two_step_return.txt) exercise the physical cut cases and signed alternatives. The geometric deductions and asymptotic inputs are written, without proof-assistant verification.
