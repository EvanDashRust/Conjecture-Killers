# One residue obstruction for all frequent receiver labels

31 December 2026 UTC. Use [plain terminal shadow](plain_terminal_shadow.md) and the common ordinary-derivation setting of [weighted linear closure §5](weighted_linear_closure.md#5-a-stronger-consequence-inside-a-common-ordinary-derivation). Fix the stable modulus H by restriction. The following combiner handles **arbitrary many different receiver labels** without identifying their actual sites. Constants may depend on H and the fixed expansion. By the preceding reduction it suffices to consider \(H=2m\) divisible by 16 and having a nontrivial odd part.

Write \(\mathcal P\) for the residues of arbitrarily large dyadics modulo H. In particular \(2\mathcal P=\mathcal P\). The fact that doubling preserves this obstruction gives a single global residue set without translating different receivers by different offsets.

## 1. A single trace

Take a simple bare path P of whole clean central links of total length \(\Omega(n)\), as in [receiver mass §4](weighted_receiver_mass.md#4-many-separated-expensive-arms). This uses fixed positive expansion, the negligible number of removed bad endpoints, and longest through paths on the traversed links. One may change each through path independently, retaining linear length since the through sizes are bounded absolutely for fixed expansion and each is nonempty. Remove from service the negligible number of links failing the individual fold or too large for the local comparisons. As in that proof use alternating links to make disjoint matching tests. At each remaining link use the bare passage containing the exact window in [nested power spokes](nested_power_spokes.md#pole-degrees-and-the-first-long-series-piece), and consider \(m-1\) consecutive **internal** positions in the exact window. Give each position its one power offer Q, with its fixed actual path of logical slots to a receiver in K.

For a sufficiently small fixed \(\epsilon>0\), record all residues x available at cost at most \(\epsilon M\) along this one arm. With coordinate i from the first anchor of that link and initial potential \(\phi\), the two traces of x are
\[
                              x+\phi+i,\quad x+\phi-i .
\]
Indeed each trace is an actual price to the corresponding exit anchor plus its potential, using the link-length congruence and \(2\phi=0\). A trace record includes the receiver and exit orientation. Delete records of any such class with fewer than \(R^{40}\) occurrences on P. This loses only \(O_\alpha(|K|R^{40})=o(n)\) links. For all remaining positions use the whole recorded sets. When routing a frequently occurring trace, the full original list of its occurrences is available.

Let V be the union of all frequent traces **over all receivers**. Then
\[
                                (V+V)\cap\mathcal P=\varnothing.       \tag{1}
\]
Indeed suppose traces a,b violate this. At one common label take the two designated records there. At different labels take **two occurrences of a at its own label and two of b at its own label**. In the first case the traces sum to \(a+b\), in the second to \(2(a+b)\), again recurrent. Each label is visited once.

Realize the one or two connections between labels by [receiver mass §3](weighted_receiver_mass.md#realizing-each-of-the-short-connections), prescribing the exit orientations of the records. When there is just one label there is just the final prescribed connection. The proof there permits a separate selection from any class of this size on each side of a connection. Indeed the directional extensions use the common P to avoid the other record's link, and a previous short connection consumes \(O(R^4)\) sites of E. Earlier exclusions, spoiling at most \(O(R^{24})\) positions, do not exhaust either class. No equality of the two arm prices is used, only that the recorded residues have the intended orientations at the true receivers. Between the two labels the short bare connection has its endpoint potential sum as residue. At the final connection choose the target power in the correct residue and a fixed linear range below the available upper endpoint, uniformly over the finite number of residues. Make \(4\epsilon M\) less than half its lower endpoint. All short connecting costs are \(o(n)\). The residual length has the required endpoint class and lies in the prescribed interval. The constructed cycle is simple. This proves (1). Neither passing twice through one receiver nor lifting an identification of two receivers would justify it.

## 2. A necessary cyclic table

At one surviving exact window subtract the common initial potential from V. This preserves (1), and gives both \(x+i,x-i\in V\) at each station i for every recorded x. Shifting every coordinate and V together by m also preserves the tests. Therefore one can take consecutive positions
\[
                       i=s+1,\ldots,s+m-1,\qquad 0\le s<m ,
\]
and by reflection restrict to \(s\le m/2\).

Every i must pass one of the following tests.

* **Small offer.** Some actual power \(Q_i\in\{1,2,\ldots,2^{v_2(H)-2}\}\), using just powers of two, has both traces \(Q_i\pm i\in V\). Indeed if the selected Q is \(\le\epsilon M\), its double is a sum of two traces and hence cannot be recurrent. The displayed upper bound follows.
* **Large offer.** For some parity e and every t of that parity modulo H, some
\[
         q\in\{1,4,8,16,\ldots\}\pmod H
         \quad\text{satisfies}\quad t+q+i,\ t+q-i\in V.             \tag{2}
\]
This is [plain shadow §7](plain_terminal_shadow.md#7-all-depth-phases-and-the-two-adic-part), which also permits discarding the \(o(n)\) high-excess exceptions separately for each of the boundedly many station roles. The large-arm criterion depends only on i up to sign modulo m. If i is increased by m, change t by m throughout. In (2), if \(-t-i\) or \(-t+i\) is in V then only \(q\notin\mathcal P\) need be considered, by (1).

Within the window two chosen small offers satisfy
\[
                    Q_i+Q_j+|i-j|\ne 2^\ell\quad(\ell\ge2)
\]
except possibly for a matching of pairs. Such a pair must have both offers at least two and separation neither one nor a power of two, by [the original parallel-arm selection](nested_power_spokes.md#supplying-every-position). This is the only within-link test used here. It is justified by the successful fold.

These tests give a finite calculation for each H with **no volume parameter**. Labels are omitted only by (1). A surviving numerical table would not imply that its traces coexist on physical arms.


## 3. A local reflection test independent of the odd factor

The following finite relaxation excludes entire families, even when the odd part of H is unbounded. Write \(R_2=2^{v_2(H)}\) and use R for \(R_2\) **only in this section and its script**. Lift V to the periodic set of all integers in those classes. No two elements, allowing repetition, sum to an actual power of two at least R. This only uses (1), since every such power is recurrent modulo H.

Suppose the window, after reflection if needed, contains positions \(1,\ldots,n\) modulo m as a single uninterrupted interval. Shift V by m if needed. For the small positions use the previous rules. For any large position i with its parity e we have these additional restrictions on ordinary integer coordinates.

1. If e is even, then \(p-i,p+i\) both lie in V for some \(p\in\{1,4,8,\ldots\}\) with \(p<R/2\). Use \(t=0\) in (2). The sum of the two traces is \(2p\).
2. Fix an integer x with \(x-i\equiv e\bmod2\), and suppose \(x\in V\) or \(x=0\). For **each** sign, some \(p\in\{1,4,8,\ldots\}\) satisfies
\[
                           p-x,\ p-x\pm 2i\in V ,
\]
with \(p<R\), and even \(p<R/2\) when \(x=0\). Use \(t=-x\pm i\) in (2). If \(x\in V\), its sum with the first offered trace is p. At zero use the first offered trace twice. Thus each restriction holds without requiring that the same power work at different signs or x.

One can omit periodicity entirely in these tests and require rule 2 only for \(|x|\le B\) at a chosen finite B. Small offers retain the genuine forbidden physical pair test. Only integer coordinates actually queried need to be included.

## 4. Finite exclusions and verification

The [finite checker](check_combined_trace.py) with [receipt](check_combined_trace.txt) obtains these contradictions.

| Two-part R | Consecutive positions n | Test |
|---|---:|---|
| 16 | 14 | Integer rules at \(B=5\) |
| 32 | 32 | Integer rules at \(B=32\) |
| 16 | 23 | Full residues for \(H=48\), all starts |
| 32 | 47 | Full residues for \(H=96\), all starts |

If the odd part is at least five then \(m\ge5R/2\). Each of the positive and negative intervals of the n positions for the indicated integer test is contained in the period, and these two closed intervals of integer positions are disjoint modulo m since \(2n<m\). The window with one missing residue contains at least one of them as a consecutive interval. Thus the integer test suffices. The odd part three is exactly the remaining pair of finite residue tests. The reflection of a window with missing residue s has missing residue \(-s\bmod m\), so the script needs only \(0\le s\le m/2\). An overall lift by m after this reflection is harmless.

For clarity the Boolean variables V in the script indicate that a trace is present. A small option at i implies its two traces. A large option of parity e activates the corresponding list of existential tests. Each witness variable only implies its trace pair, with one disjunction requiring a witness for each activated test. At a forbidden physical small pair a conflict variable can exempt the pair only when the separation and both prices permit it, and any two conflicts sharing a site are mutually excluded. The formula does not require uniqueness of a chosen small price, a large parity or an arithmetic witness. Every real configuration could choose just one where needed and declare the other options false. Thus unsatisfiability suffices.

The computation uses python-sat. Glucose 4 generates a proof and the script checks each added proof clause by reverse unit propagation with MiniSat 2.2 until a contradiction. It can retain earlier verified clauses even after the generating solver deletes them. These are finite computational exclusions, not formal verification of the graph reduction.

Combining the table with [the lower valuations](plain_terminal_shadow.md#7-all-depth-phases-and-the-two-adic-part), the stable modulus of a putative common-scale fixed-rate expanding sequence must have
\[
                                     64\mid H .
\]
Since the odd part is at least three, we also have \(H\ge192\) and \(m\ge96\). By the [minimum-degree anchor count](hub_difference_basis.md#5-consequences-and-an-arithmetic-limit), with the original expansion preserved up to a vanishing loss, a fixed logical rate in this setting is at most \(1/95\). There is no universal exclusion of the remaining two-parts here. In particular the reflection table does not give a test at all powers just by scaling the coordinates.


## 5. A uniform bound on actual frequent receivers, including arbitrary large arms

There is also a consequence for **every fixed H**, with no upper restriction on the two-part. It removes the price logarithm in the size of the actual receiver set when counting large arms on the bare path. Use the common-scale hypotheses of Section 1 and an even H with odd part r greater than one. Let \(P_m\) be the nonempty set of residues of arbitrarily large powers modulo \(m=H/2\). Up to \(o(n)\) whole links of the path, the following arms together can end at **at most**
\[
                                m-|P_m|-1
\]
different actual K labels.

* At an internal position on its fixed bare passage, take any simple logical route to a first K contact, missing that passage except at its start, avoiding the anchors, and staying in the link and its private hanging material before the last slot. Use genuine whole slots as in the original receiver argument.
* Count every such arm with a power in its menu, including a unit or two. This includes every direct genuine slot from an internal position to K.
* Also count, without a power requirement, every such arm of maximum \(b\ge cM\) for any fixed \(c>0\). Constants in the exceptional bound may depend on c.

To verify the direct-slot assertion, a bare slot is immediate. Otherwise identify the two poles of the physical slot network after excluding a direct pole edge if one is present (in that case use the edge). A duplicate gives a common neighbor and price two. In the simple test all interior sites are full, and the merged site has degree at least two. A forced dyadic must open to the required actual power.

Here it suffices to consider the path P with its fixed through passages; no union over incompatible choices of P is necessary. At each occurrence keep both orientations of each recorded price \(x\le\epsilon M\). There are at most \(O_\alpha(|K|)\) combinations of position, potential, bare length, label and residue. Delete links admitting any such record that occurs on fewer than \(R^{40}\) distinct links of P, with R the original expansion parameter. This costs \(o(n)\) links, even if many internal routes are possible. The high-excess exceptions of Section 2 can similarly be deleted **for all options**: for each label, if \(R^{40}\) different links admit a high-excess arm to that label, take two separated links with short bare connection, choosing a single such witness in each. The interval contradiction is the original one. This costs \(o(n)\) links. In selecting links the conflicts of different positions within a link require no joint realization.

At every surviving arm in the statement, some price \(x\le\epsilon M\) is a unit modulo r. A small power suffices. If an arm has a larger power, or has \(b\ge cM\), take a largest raw X and the other terms at minima as in [Sections 3 and 5 of weighted closure](weighted_linear_closure.md#3-an-individual-large-raw-on-the-selected-arm). We get \(p_X\gtrsim M\) and the other terms cost \(o(M)\). The grid test (3) of [plain terminal shadow](plain_terminal_shadow.md#7-all-depth-phases-and-the-two-adic-part) applies; choose t of its specified parity with \(t=0\bmod r\). The hit is a unit modulo r. Equivalently one can simply apply Section 5 of that note to the **odd** modulus r and the shift by the other terms. This argument is uniform over individual choices by restriction to a sequence of offenders.

Choose one such residue at each surviving label y, writing it \(x_y\) modulo m. A sum over any bounded number of different labels cannot lie in \(P_m\). Indeed on each label take two frequent occurrences with the chosen signature, one exiting to the left and one to the right. Together their traces sum to \(2x_y\) modulo H. Use these labels in a cyclic order with short bare connections and one prescribed connection, exactly as in Section 1. For up to m labels choose \(\epsilon\) originally small enough to fit \(2m\) arms beneath the fixed lowest target in the selected period. Only this many labels will be needed.

Start in the cyclic group modulo m with the set of sums \(\{0\}\). For each new y add the two choices \(\{0,x_y\}\). Every step strictly increases the set: otherwise it is invariant under \(x_y\) and contains its subgroup. Since \(\gcd(x_y,r)=1\), the subgroup contains every multiple of the two-part of m, in particular \(P_m\). This is impossible. After \(m-|P_m|\) labels the sum set has size at least \(m-|P_m|+1\), again impossible. This proves the bound.

Unlike a bound on the number of frequently used labels **per price scale**, this gives one fixed set of real exceptional sites for all the indicated prices together. It does not imply that all other short multi-slot routes carry unit residues. A short multi-slot path with no power and only prices sharing factors with r is not included.


## 6. The effective modulus after allowing all short receiver choices

There is a related arithmetic constraint. For each receiver y used in the frequency test, let \(V_y\) include its frequent traces, and put
\[
    D_y=\{0\}\cup\{(a+b)/2\bmod m:\ a,b\in V_y,\ a+b\ {\rm even}\},
                    \qquad D=\sum_y D_y\subseteq\mathbb Z/m .
\]
Division by two on an even class modulo \(2m\) is unambiguous modulo m. We may include every frequent trace originally retained, not just the witnesses to the previous section. Then \(D\cap P_m=\varnothing\). Any attainable sum can be realized with at most m nonzero summands: in accumulating these sets, skip any one leaving the current sum set unchanged. The actual rotation through at most m receivers uses the two selected traces at each, with the same frequency and cost check as before.

Let \(g\mid m\) be the period, meaning D is the full inverse image of a set modulo g and g is the least positive such divisor. Then \(32\mid g\) and g has a nontrivial odd part. Indeed if g is a power of two then 0 in D already forces a recurrent hit. Reduce the union V modulo \(2g\). Its sum with itself still avoids the classes of arbitrarily large dyadics modulo \(2g\). For two traces from one label this follows by halving their sum and using D modulo g. At two different labels use the double-copy argument from Section 1: the residue \(a+b\bmod m\) itself belongs to D. In either case a recurrence modulo g would lift since D is the **full inverse image**, and reduction of \(P_m\) onto \(P_g\) is surjective.

Every large-position rule (2) survives this projection, since every parity class can be lifted with its specified parity. Every small power still in use must have twice its value nonrecurrent at the reduced modulus by the opposite traces. The actual small-offer pair constraints persist on a subwindow of length \(g-1\). Thus the same station proof and finite tests apply at \(2g\) and give \(64\mid 2g\). This gives a constraint on the period of the full sum of short choices, beyond the size of the original stable modulus.


## 7. Every interior receiver of a clean successfully folded link

One can in fact bound the **union of all actual K neighbors** of the open links, including their interior hanging parts, along the selected anchor path, up to deleting \(o(n)\) links. The same bound \(m-|P_m|-1\) holds. There is no price cutoff in this conclusion. The end anchors themselves are excluded from the neighbor test.

Use the whole bare through graph F of one clean successfully folded link. For a through site x other than the two anchors consider its edges to K and the logical components off F at x, restoring the corresponding physical slots. A direct edge of the expansion from x to K gives price one. Otherwise any incident open physical component W under consideration meets the through graph only at x. Include all edges from W to x and to K and all edges inside W. Every W site is full, by cleanliness, privacy and the one-joint property of hanging components. It must see K by the one-joint comparison. In the successful fold merge all K ends to z. Each of x and z has **one or two** incidences here. If one has degree at least three, prune the other if a leaf and invoke the strict one-defect comparison. Simplicity and dyadic avoidance of this test follow from successful folding. This argument also works on a component internal to a direct nonbare slot to K.

If there is only one actual label, the ordinary power test of Section 5 supplies access to it through W. Suppose instead there are two distinct actual labels z,w. They have one edge each. We show that **each specified label**, say z, admits either price two or a unit change from x using only W internally. No passage through the other label is used.

Write v,u for the inward neighbors of z,w respectively. In a successful fold they differ, as otherwise there is a duplicate. We include the coincidence check below for the local two-label unit calculation in isolation.

* If x sends two incidences, take \(D=G[W]\) with x and its two edges adjoined, where \(G[W]\) means the true retained graph on W. If v and u differ, the ends x,v have degree at least two, and at most one extra bivalent u is possible. The [one-spare theorem](spare_unit.md) gives the change, to which the last edge to z is added. If \(v=u\), the same proof applies unless v is a leaf in D. In that case its remaining neighbor y cannot be x: W is connected and x has two different W neighbors. Remove v and apply the same theorem at x,y, restoring the two final edges.
* If x sends just one incidence to a, use W from a to v and the two outer leads. Equality \(a=v\) gives price two. Otherwise the same unit theorem applies immediately unless a and u coincide and a is a leaf of W, or v and u coincide and v is a leaf of W. In either case remove that leaf, moving the corresponding end to its neighbor. This neighbor is distinct from the opposite end. Indeed if the leaf joined directly to the opposite end, any further part of W would have only that end as its boundary with all other sites full, impossible by the one-defect comparison. Without a further part, the opposite end would have degree just two in the original piece. Thus the two new ends are distinct and have degree at least two, all other sites full. Apply the unit theorem and restore the leads.

All these graphs are physical and below N. Every resulting path projects to a simple logical route, with whole slot passages. Different witnesses for a price pair need not use the same route.

At each through site and for each real label under consideration, choose a through passage visiting that site. An individual K record can use **its own** through passage in this link. The selection of short and long connections in Section 1 still uses the common sequence of anchors on P and the portions of P outward **from the chosen exit anchor**. The newly chosen passage differs from P only inside its own link; its internal contacts cannot be visited by those outward stems, since closed links are selected separated on P. The connection costs and frequency thresholds are unchanged. The data still include initial potential, position and bare passage length, with boundedly many possibilities, and high-excess exceptions are paid separately per actual label as before.

If a specified label has any offered arm of maximum at least \(\epsilon M/2\), it contributes a cheap x coprime to r by Section 5 (here x denotes the price, not the through site). Otherwise all the just-proved choices are cheap. A power gives a coprime residue. A pair differing by one contributes **both** normalized residues as options at this label, by repeating each separately with opposite exits and matching its own positional data. These two possibilities generate the whole group modulo m, even when neither is an individual unit modulo r. In the sumset growth proof of Section 5, lack of strict growth would imply invariance under both translations, hence under their difference one. This is impossible. Thus every interior label contributes strict growth, proving the assertion.

This counts names at the link interiors, not sites of K adjacent only to the anchors, nor the degree of one name. All merging was only for the local successful-fold comparison. The obstruction allowing a single genuine receiver of very large degree has not been ruled out.


## 8. A single accessible direction suffices for arbitrary matching records

The upper bound \(m-|P_m|-1\) on receivers also holds on **any given matching** of clean links for the arms of maximum at least \(cM\) in Section 5, up to \(o(n)\) links. No common bare path through the matching is required. There are two differences from the preceding argument.

First, for a large arm and **either specified exit direction separately**, a cheap actual price x exists with its trace \(a=x+\phi\pm i\) a unit modulo r. This follows from the odd-modulus statement of [plain shadow §5](plain_terminal_shadow.md#5-reachable-powers-at-a-fixed-shift-when-4nmid-h), using the other minima and this *particular* approach shift. The high-excess exceptions are removed before this step. In the matching case two members at one receiver already have a short bare connection between their closed sets by expansion and diameter, stopping at first hits, which are anchors. The interval-excess test requires no prescribed orientation.

Second, keep those labels with a class present on at least \(R^{40}\) distinct matching links after fixing both achievable traces, the marked position, the through length and the initial potential. Discard links supporting any infrequent class. This costs \(o(n)\), since \(|K| R^{40}=o(n)\) and the other data are bounded. Use R again for the original expansion parameter.

For each frequent class there is **one fixed direction** satisfying this robustness condition. After any forbidden vertex set F of E with \(|F|\le R^{20}\), at least one quarter of the class has its closed link disjoint from F and its designated endpoint in the giant component of
\[
                        E-F-\text{(the open part of this link)}.
\]
Otherwise take two separate failures, one in each direction, and union their forbidden sets. The union leaves a giant with all but \(O_\alpha(R^{20})\) vertices by expansion. Almost all matching links in the class are intact and entirely in that giant, by disjointness. On deleting the open part of one intact link, every component of the former giant must still touch a surviving anchor of this link, since these are its only exits. In particular **at least one** of the two endpoints is now in the new giant. Restoring other forbidden sites cannot destroy membership in the giant, which has more than half the order. This contradicts the two failures. The argument chooses a common direction, not a common endpoint.

Use twice the selected trace \(a_y\) at each receiver y, in the same robust direction. For the short connections forbid earlier material of E and their closed links, of size \(O_\alpha(R^4)\). Select one record and a simple stem from its exit anchor of length \(R^{14}\) avoiding those sites and its own open link. Such a stem exists in the giant. Indeed pruning after the indicated small deletions retains a fixed-rate expander of order \(\sim n\), containing a path of linear order by depth-first search. Reach it at first hit and take the longer portion. The stem need not itself be used in full. Add it and the first closed link to the temporary forbidden set to choose a second record with its own such stem. The two stems are disjoint and miss both open links. Delete just earlier material and the two open links to connect the chosen ends. Retain both nonchosen anchors. Neither is used on a chosen arm section, and a stem may meet its own nonchosen anchor.

At this latter deletion each stem reaches the half-expansion pruning within \(O_\alpha(R^4)\) sites, since only that many sites were discarded. Trim the stems at first hits, connect inside and simplify. This gives \(O_\alpha(R^4)\) length, preserving the stated size bound over at most m steps with fixed m. The path between anchors is bare and has the required potential sum. For the last prescribed connection take the same deletion and stems. After any one further deletion one of the stems survives and is longer than the complement of the giant. This gives the endpoint test in the prescribed-anchor theorem. In fact each anchor reaches the surviving large component before that further deletion. No part of the earlier physical route uses the nonchosen anchors of the last two fresh records.

The same cyclic sum argument now applies to \(a_y\bmod m\), since each is coprime to r. Receiver visits use two arms of the same orientation on different links. This proves the matching assertion. It does not require that the less accessible direction work too. A bounded multi-slot arm of only nonunit shifted traces does not get this one-sided conclusion by the power test alone.


## 9. Global anchor exception

There is one set of \(O_\alpha(R^{42}|K|)=o(n)\) anchors such that **every clean link with both anchors outside this set**, supporting any large arm of Section 8, sends it to a single fixed list of at most \(m-|P_m|-1\) actual receivers. This is a matching-number conclusion on all links simultaneously. It is not a bound on the number of links incident to the exceptional anchors.

Here are the quantifiers. The high-excess exception is paid separately at each receiver by a maximal matching. A matching of \(R^{40}\) links admitting such a witness at that receiver is impossible by the short connection in Section 8. Put the endpoints of a maximal matching among those exceptions into the anchor set, for each receiver. On all remaining links the individual shifted cheap records of Section 8 hold uniformly. For each label supporting a matching of \(R^{42}\) such links, keep a matching and thin it to a common class, still of size at least \(R^{41}\). If there were \(m-|P_m|\) such labels, select \(R^{40}\) links from each to obtain a single disjoint matching. Indeed each earlier selection spoils at most twice its size in any one later matching. Now use the robust directions and cyclic-sum proof directly on those frequent classes. For all the remaining labels add the endpoints of a maximal matching of their eligible links to the exceptional anchors.

The same proof includes, in that **same** list, the unit-change cases at two-label components in Section 7 on clean successfully folded links. If any route to the specified label has maximum at least \(\epsilon M/2\), use that large route. Here fix the common threshold for the large-arm test at most \(\epsilon M/2\). Otherwise use the two cheap prices differing by one with a common through passage. They admit both variations in either prescribed direction. If Section 7 instead gives a price of two alone, the specified position has a two-edge passage \(x,a,z\). In this latter case we make **no** assertion of inclusion without a second test or a large route. The shifted number \(2\pm i\) from the only robust side need not be a unit modulo r. The robust orientation argument is justified for the pair by allowing independent choices of the actual arm used at the same site. As in Section 7 the subgroup generated by the two normalized options is the whole group.



[Receiver controls](check_receiver_trace.py) with [receipt](check_receiver_trace.txt) enumerate the degree checks on every connected atlas graph up to six open sites with one or two base incidences and two label incidences, including the optional coincidence case. They also exercise projected periods and the subgroup calculations. These checks do not test the asymptotic selection of links.

**Remaining obstruction.** The numerical upper bound here counts receiver names, not the total incidences at those names. The integer relaxation was also tried at two-part 64. The small truncated variants admit assignments and larger runs tried in this pass did not establish infeasibility. Neither outcome is evidence of a realizable physical configuration.


In particular on a successful fold at most **one** of two actual labels in a component can be in the singular price-two case of Section 7. If it occurs the two fixed leads go through the same vertex a and all x-to-that-label passages in this component have price two. The opposite label cannot use a as its inward neighbor, by simplicity after merging. It therefore has the genuine unit-change conclusion and is counted in Section 9 unless an anchor is exceptional. Both labels were counted on the common path in Section 7. This distinguishes a pair of physically different access menus from the claim that both necessarily vary by one.


## 10. A low-multiplicity trace in every long enough window

Suppose \(H=2^k r\), with \(k\ge6\) and odd \(r>1\). Put \(q=2^{k-5}\). A trace is called frequent at a label using the same threshold as before. Consider the union U of only those traces frequent at **at least q different actual labels**. For this argument choose the small fixed price cutoff so that up to \(q\le m\) visits fit under the chosen linear return budget.

Reduce U modulo \(H'=H/q=32r\). Its pair sum still avoids all recurrent powers modulo \(H'\). Indeed if a,b gave a hit, take \(q/2\) distinct labels supplying a and another \(q/2\) supplying b, all different. This is possible even when the two label lists coincide. Use the corresponding trace twice at each label. Their sum \(q(a+b)\) is recurrent modulo H, and the short and one prescribed connections prove the same physical contradiction. This application uses actual distinct labels to scale the sum. It would be invalid for two rare traces known at only the same label.

On each surviving exact segment, every consecutive \(H'/2-1\) internal stations contain at least one recorded trace outside U. Otherwise project this subwindow modulo \(H'\); the rules of Section 6 (small-offer upper bound, large-offer coverage and physical pair constraints) persist with this smaller trace union, contradicting the two-part 32 test. Thus the residual phenomenon requires multiplicity below q in **every** such window. In particular at \(k=6\) each of these windows has a trace frequent at exactly one actual receiver.
