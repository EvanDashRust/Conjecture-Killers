# Pass 432 — Exact first-event grammar for the new circumference ceiling

2026-12-29 UTC. **Written conditional certificate reduction, not an evaluated cutoff.** This pass follows Mabel's [absolute circumference synthesis](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/absolute_circumference.md) and [first-crossing test](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/first_circumference_crossing.md). The large-rim and regional statements are inputs, not independently certified here. We replace the final exhaustive census of all physical graphs through the enormous first-crossing order cap by an exact finite grammar of menus and three minimum-order sentinels. The distinction between a raw interval failure and a counterexample remains essential.

## 1. Parameters and two actual obstruction orders

A body means a finite simple dyadic-free 2-connected two-port graph, exactly the two ports bivalent and all other degrees at least three. Write \(A(P)\) for its actual simple terminal length set. Write W for the property that \(A(P)\) contains \([l,2l+3]_{\mathbb Z}\) for some positive integer \(l\).

Let \(N\) be the least order of a one-defect witness (minimum degree two, at most one bivalent, all other degrees at least three); let \(F\) be the least order of **any** body failing W, without an order license. A missing minimum is \(+\infty\). Neither is an input to the computation.

The comparison class in the new circumference argument is precisely the bodies of order \(n<N\) and \(n\le F\). All their strict descendants pass W, even if the root fails. Use the actual opened atoms and the real slots. As in the source, a first crossing of \(s\ge3\) is an occurrence whose opened logical circumference is at least \(s\), while every proper descendant opening has circumference below \(s\).

Fix \(s\) before any finite test. Set \(P_s=Q(s)=2^{139}s^{78}\). Obtain the regional cutoff \(B_s=\max(4,60z_s^5)\) at the fixed parameters \(J=1,\delta=1/(P_s+2),\Lambda=P_s+3\), using the cited regional theorem and its own finite test. Put \(a_s=\lfloor(B_s-3)/2\rfloor\). We use these consequences of the cited first-crossing proof:

* Every ordinary occurrence of maximum opened circumference below \(s\) in the comparison class has true raw maximum at most \(P_s\).
* A first-crossing root has children with that price cap, hence every actual slot has the fixed proportional interval bound. Its skeleton has at most \(B_s\) vertices.
* The same regional bound holds for a small-circumference occurrence of the comparison class, because its children also have maximum at most \(P_s\).
* Every nonbare slot of each such opening has at most \(a_s\) children, by the actual circuit excess test. All these openings are rigid, since W on children excludes the parallel opening. The cubic no-defect branch of an actual one-defect minimum has order at most \(B_s\) by marking the three neighbors of a deleted vertex.

No numerical bounds on \(N,F\) enter these *fixed* data. In particular \(P_s\) is not the maximum of a possibly enormous crossing root.

## 2. The raw menu grammar

The following finite generation is deliberately wider than the licensed comparison class. It does **not** impose either unknown minimum. Every retained row nevertheless has a genuine physical reconstruction. It uses the [physical grammar](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/realized_grammar.md) with the circumference flag and exact minimum-event selection below.

Generate passing child records by increasing raw maximum \(b\le P_s\). Enumerate simple 3-connected skeletons \(R\) with at most \(B_s\) vertices and distinguished marker edge whose two endpoints have degree three in \(R\). Open the marker; demand that the circumference of the opened logical graph be below \(s\). Every remaining edge is either a bare real unit or a series slot with \(1\le q\le a_s\) children already generated at smaller raw maximum. Choose each of the \(q+1\) joins to be a unit edge or an identification, with unit joins at parent ports. Denote the number of identifications by \(z\). The raw menu of this slot and the count of nonanchor physical vertices are exactly
\[
       A=(q+1-z)+\sum_{i=1}^q A_i,\qquad v_{\rm open}=\sum_i n_i-z.
\]
Use disjoint copies even if a child menu occurs repeatedly. Demand simplicity, the exact degree incidences and all genuine simple logical cycle sums avoiding \(4,8,16,\ldots\). The children already avoid those lengths internally. Evaluate the exact union of menu sums on all simple logical port routes to get the new raw menu \(A\). Retain it only if its maximum equals the current \(b\). The body order is the skeleton order plus the open counts. All of these computations are finite and use integers. At an arbitrary raw row its output may fail W.

If it passes W, store a minimum-order realization at that **entire raw menu**. Do not store only its hull, a chosen interval, a residue set, the shortest price, or its maximum. Every proper child has strictly smaller raw maximum: its containing slot has raw maximum at least its own, and a real terminal route through that slot has another positive edge because the opened simple skeleton has no terminal edge. Thus increasing \(b\) is a topological order for the generation. The number of child terms is already bounded by \(a_s\), so the finite record-building loops do not depend on the unknown physical order.

If it fails W, record its order as a possible minimum failure \(f_s\), but do not use it as a child. This is a raw physical failure even if its order turns out to be at least \(N\). It is not automatically a counterexample.

Now enumerate a **single** final layer with the same skeleton, joins, real circuit checks, and child catalogue, but demand opened circumference at least \(s\) and place **no** \(P_s\) bound or W requirement on the root output. Store the smallest physical order of any such row, called \(c_s\). A missing row gives \(+\infty\). This is the raw first-crossing sentinel. No large physical graph census up to \(U(s)\) or \(D_s\) is needed here.

Independently enumerate the simple 3-connected cubic graphs through \(B_s\), testing actual dyadic avoidance. Let \(k_s\) be the smallest order of a witness among them, or \(+\infty\). Every finite \(k_s\) is already a direct witness. The cubic rows can in fact be tested in the same skeleton enumeration before opening the marker.

### Why the flag survives replacement

The minimum-order compression is exact, even for the circumference flag. A child copy with the same terminal menu and smaller order gives the same physical incidence counts at external joins, the same through spectrum and the same tests on all external circuits. Internal cycles remain dyadic-free. Terminal ports are always bivalent. Every constructed child has all its recorded opened circumferences below \(s\).

For clarity, the top skeleton in a generated rigid row really is an opening of the reconstructed graph, not an invented weighted projection. Let \(I\) be all sites except the two body ports. A proper subset \(X\subset I\) with at most two outside neighbors cannot contain an unremoved skeleton anchor. Delete its boundary sites: an anchor deletion deletes one skeleton vertex; a deletion in a slot interior disables at most one skeleton edge. In the 3-connected marker completion, at most two such faults leave the surviving skeleton connected (after one vertex deletion it is 2-connected). If at least one body port survives, a path from the anchor to the first surviving port does not use the marker. Realize each retained slot along a physical path missing the faults. This path contradicts the boundary of \(X\). If both ports are removed, the remaining internal graph is connected, since the marker completion minus the ports is connected and the remaining pieces of each incident slot reach their surviving end. Then a proper \(X\) with both ports as its only boundary is impossible.

Hence a two-boundary proper set lies off the skeleton anchors. If it intersects the interiors of two distinct slots, each intersection individually has at least two exterior neighbors by 2-connectivity of the physical root. Their neighbor sets share at most one site by simplicity of the skeleton; no edges join different open slot interiors. Their union would have at least three boundary sites. A maximal such set is therefore exactly the whole nonempty interior of one slot. The series list is recovered as the nonbridge blocks of that slot with the actual joins; a child's internal decomposition is recovered recursively. This is the maximal-interior construction, with the marker never used as a physical edge. It proves the flag for the minimum-order realization as well as for the original row.

Conversely, each actual comparison-class body satisfying the small-circumference hypotheses or the first-crossing hypotheses decomposes into these templates. Induct on the strict decrease of child raw maxima. Replacing every child by its stored representative preserves its actual menu, leaves the circumference flag valid, and never increases the physical order. Thus a licensed small-root W failure yields \(f_s\le |P|\), and a licensed first crossing yields \(c_s\le |P|\). We need not require all raw rows to be licensed. This distinction is what allows the following minimum-order argument.

## 3. Exact decision at each threshold, without testing N or F by census

**Claim.** The comparison class has a first crossing of \(s\) if and only if
\[
           c_s<\infty,\qquad c_s<k_s,\qquad c_s\le f_s .
\tag{1}
\]
Moreover in the positive case the raw minimum reconstruction is licensed and is a minimum-order first crossing.

If any condition fails, use the genuine raw reconstructions: \(N\le k_s\) when \(k_s<\infty\), and \(F\le f_s\) when \(f_s<\infty\). Every licensed first crossing gives \(c_s\le |P|\). Thus one cannot exist when \(c_s=\infty\), \(c_s\ge k_s\), or \(c_s>f_s\).

For the other direction suppose (1) holds and the minimum raw crossing is not licensed. Either \(N\le c_s\) or \(F<c_s\). Consider the first actual event among \(N,F\); ties are assigned to \(N\).

* If \(F<N\) and \(F<c_s\), choose a least W failure. It is in the comparison class. If any opening reaches \(s\), its deepest such occurrence is a first crossing, and the grammar gives \(c_s\le F<c_s\). Otherwise its entire derivation has circumference below \(s\), and the grammar gives \(f_s\le F<c_s\), again impossible.
* If \(N\le F\) and \(N\le c_s\), take an actual one-defect minimum, with the usual edge and defect tie-break. If it has a bivalent vertex, remove that vertex. Every two-port block in the resulting chain has order strictly below \(N\), hence strictly below or equal to the W-failure threshold with strict inequality to \(F\). All these blocks pass W. Their independent intervals and the actual closing joins then produce a dyadic by [serial reassembly](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/serial_reassembly.md), contradiction. Otherwise the minimum is 3-connected cubic; the same regional cutoff bounds its order by \(B_s\), so \(k_s\le N\le c_s\), impossible.

These cases include a tie between the two obstruction orders. No use is made of the larger physical graph class being absent. Therefore the raw minimum crossing is licensed. The exact strict inequalities in (1) matter: equality to the W-failure order is allowed, equality to the one-defect minimum is not.

It follows that Mabel's threshold procedure can run with only the regional certificate search and the three finite sentinels. Start at \(s=3\); increase it until (1) fails. Under the absolute large-rim input, this terminates, since otherwise the positive case of (1) would give a licensed growing sequence. No computable rate in any limiting theorem is required.

## 4. What the stopping round settles, and what it does not

At the stopping round the comparison class has no first crossing, hence every licensed body has all opened circumferences below \(s\). In fact there is the exact first-event identity
\[
                    \min(N,F)=\min(k_s,f_s).
\tag{2}
\]
The inequality from left to right is immediate because the raw candidates are genuine. If the opposite strict inequality held, use the first actual event: if \(N\le F\), serial reassembly again forces the 3-connected cubic branch and \(k_s\le N\); if \(F<N\), the least failure is licensed and has no crossing of \(s\), hence \(f_s\le F\). Both contradict the strict inequality.

Consequences:

* If both sentinels are infinite, the finite round proves the one-defect conjecture and W, conditional on the cited large-rim and regional inputs.
* If \(k_s\le f_s\) is finite, the cubic witness is an actual minimum in the enlarged class.
* If \(f_s<k_s\), we have located the exact least raw W failure and proved \(N>f_s\). Equality \(N=F\) would have been the cubic branch and supplied a smaller or equal \(k_s\). The list of all minimum-order failing menus can be retained. Test each for a direct actual closure counterexample, but a mere W failure need not imply one. In this branch no unrestricted numeric upper bound on \(N\) follows yet.

Thus the finite obstruction is sharper than a generic bounded exceptional body: it is the exact first event, with a reconstructed graph and exact terminal prices. In particular this is **not** a guaranteed decision procedure for the original conjecture. The first event can be a W failure rather than a counterexample. It remains necessary to evaluate the round, audit the entire dependency chain (including all comparisons at passing roots), and if necessary eliminate the actual uses of a failing menu. There is no new end-to-end Lean proof.

## 5. Finite controls

`Pass432GrammarControl.js` checks the physical maximal-interior reconstruction, degree and connectivity, exact path and cycle menus, minimum-order menu retention, and the strict/non-strict sentinel arithmetic on small fixtures. The fixtures deliberately include graphs that are not dyadic-free, so these checks certify only the structural/arithmetic interface, not any census lower bound or the proposed regional cutoff. The independent V8 replay is recorded in `Pass432GrammarControlResults.json`.