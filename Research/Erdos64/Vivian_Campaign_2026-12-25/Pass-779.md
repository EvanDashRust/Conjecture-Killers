# Pass 779 — Exact cyclic descent: linear instead of exponential bounds for two-track and high-diversity four-track spheres

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 778](Pass-778.md) used cyclic connectivity to bound exact-sphere cycles with at most one factor of two in their length. We now exploit two disjoint physical arcs and two actual incomparable ancestor passages. In the half-period and compatible quarter-period cases, a sufficiently long *cycle* permits **exact global descent of one common ancestor, without sacrificing any slots at all**. Earlier [Pass 751](Pass-751.md)–[Pass 756](Pass-756.md) on paths lost a substantial fraction of the interval on each descent. For closed cycles this new argument replaces the exponential size requirement by a linear one in the radius in genuine two-track and high-diversity four-track cases. No minimum degree or order bound is used.

## 1. Physical records

Fix a genuine BFS tree rooted at o in a simple dyadic-free graph. Let C be an actual simple cycle all at radius r. Index its length \(L=sN\) cyclically, for a power of two \(s\ge2\). Two tracks have sites \(x_i\) at index \(si\) and \(y_i\) at \(si+\Delta\) for \(i\in\mathbb Z/N\mathbb Z\), after rotating their start. All x-sites share an actual ancestor a of height \(h_A\ge1\) above the sphere, all y-sites share an incomparable ancestor b of height \(h_B\ge1\). Their respective immediate lower children are \(A_i,B_i\). Set \(H=h_A+h_B\).

For a record arc from one track to the other, use the ordered pair of its lower labels (A,B), regardless of orientation. Whenever two *vertex-disjoint actual C-arcs* have lengths d,e with \(d+e+2H=D\) dyadic, their ordered pairs must agree in at least one coordinate. If not, the actual tree connections between their A endpoints and between their B endpoints have lengths \(2h_A,2h_B\), live under incomparable ancestors, and miss C except at their own endpoints. They join the disjoint arcs into a real forbidden cycle.

We call pairs differing in both coordinates opposite. A nonempty family without two opposite pairs has a constant coordinate. If two opposite pairs are \((a_0,b_0),(a_1,b_1)\), any pair agreeing with both belongs to the two crossed pairs \((a_0,b_1),(a_1,b_0)\). Two crossed opposite pairs force the original diagonal pair set in turn. These are the same elementary record facts as in Pass 751; all comparisons in this pass still concern disjoint actual arcs.

## 2. Localization of a half-period palette

Suppose \(\Delta=s/2\) and \(s\mid2H\). Choose D least dyadic at least \(2H+2s\). Write \(M=D/s\), \(m=(D-2H)/s\ge2\), so \(m\le M\). We prove exact global descent when
\[
                               N\ge20M.                      \tag{1}
\]
Use the short forward record \(F_i=(A_i,B_i)\) of price \(d=s/2\) and the two long types
\[
          G_i=(A_{i+m},B_i),\qquad H_i=(A_i,B_{i+m-1})
\]
of price \(e=sm-s/2=D-2H-d\), with actual arcs from y to x or x to y in the indicated forward cyclic direction. Indices are modulo N. A short reverse record from \(y_{i-1}\) to \(x_i\) also has price d.

If F has no opposite values, one coordinate is globally constant and we are done. Otherwise fix two opposite F anchors, the diagonals. Every long record disjoint from both anchors is crossed. There exist many such records: each anchor's slot can intersect \(G_i\) for only \(m+1\) consecutive choices of i.

Suppose both crossed values occur in these good long records. Fix one actual arc of each value. The two short and two long anchors occupy at most \(2m+4\) complete slots in total (overcounting overlaps), in a union of at most four cyclic slot intervals. By (1) some consecutive run of at least \(2m-1\) slots misses all four anchors: \(N-2m-4\ge4(2m-1)\). In this clean run every short F pair is diagonal and defines a binary state. Every G or H record whose entire forward arc stays inside the run is crossed, because that arc misses the original two short anchors. For any two slots in the run at ordinary separation m or m−1, the corresponding states must differ. On the first \(2m-1\) slots in the run, these constraints include the odd cycle given by successive addition of m modulo \(2m-1\): addition by m is a generator, and its ordinary jumps have sizes m and m−1. It is impossible to alternate two states around this odd cycle. This is a finite obstruction entirely inside the actual clean run, not an assumption that the original C has an odd number of slots.

Consequently every long record disjoint from the initial two short anchors gives one and the same crossed pair, say \((A_*,B_*)\). The exceptional A indices (those unequal to \(A_*\)) lie in a union of two cyclic intervals of at most \(m+1\) slots each. Indeed \(G_{j-m}\) must meet one anchor if \(A_j\) is exceptional; an anchor at slot a can then occur only for \(j\in[a,a+m]\). Likewise exceptional B indices are in two intervals each of at most \(m+1\) slots. This is a localization of *all* actual exceptions, not a choice of a large constant subwindow.

## 3. From localization to exact global descent (half-period)

If a short arc in either direction had both coordinates exceptional, choose a \(G\)-record disjoint from it and the two original short anchors. At most \(3(m+1)\) starts can meet these three arcs, less than N by (1). This long record has the normal pair \((A_*,B_*)\); comparison is forbidden. Thus every short arc has at least one normal endpoint label.

Suppose there are both an exceptional A site x and an exceptional B site y. The two short arcs incident to x have normal B endpoint labels. Their union is a single C-interval I of length s, and y is not in it. Consider the three powers \(D_u=2^uD\) with \(u=1,2,3\). For either short direction use the complementary long price
\[
                  e_u=D_u-2H-d>0 .
\]
Either a backward arc ending at y or a forward arc starting at y of that price connects to an A track site, since the residue gap is a half-period. The maximum length is less than \(8Ms\). At least one direction from y of the maximum length avoids **all** of I: the two opposite arcs from y otherwise could both meet I only if I contained y or crossed their intervening gap, whose length exceeds \(sN-16Ms\ge4Ms>s\). Choose that direction for all three candidate lengths.

The three real A endpoints are at slot coordinates separated cyclically by at least \(2M\), since successive lengths differ by \(2D,4D\) and the total spread is below \(N/2\) slots. Each of the two localization intervals for exceptional A has span at most m≤M, so can contain at most one candidate. At least one long record therefore has normal A and exceptional B. It is disjoint from I and hence from either short arc incident to x. That short pair has exceptional A and normal B. The opposite pairs have total physical price \(d+e_u+2H=D_u\), forbidden.

We conclude under (1) that one of the two lower-name sequences is **constant on the entire cycle**. Replace that common ancestor by its actual child, retaining every slot of both tracks and preserving incomparability. No holes accumulate and no factor of the length is lost in the descent.

## 4. Quarter-period localization by equal-price records

Suppose \(s\ge4\), \(\Delta=s/4\), and \(H\equiv s/4\pmod{s/2}\). Write \(D_0\) for the least dyadic at least s and strictly greater than H, and \(M=D_0/s\). We prove the same exact global descent when
\[
                               N\ge80M.                      \tag{2}
\]
The price \(d_0=D_0-H>0\) is congruent to either \(\Delta\) or \(-\Delta\) modulo s. In the corresponding single orientation, every start on one track leads by a forward C-arc of this price to the other track. Two such arcs, if disjoint with opposite pairs, would yield the actual cycle of length \(2d_0+2H=2D_0\).

Order this one family of records by its cyclic start slots. If no opposite pairs occur, one coordinate is globally constant (both coordinate sequences cover all their track slots, shifted bijectively) and we are done. Otherwise fix two opposite records. Every record disjoint from both has one of the crossed pair values. All records intersecting a fixed arc have starts within a cyclic interval of at most \(2M+1\) slots: their equal lengths are \(d_0<Ms\) and their start spacing is s. Thus outside two such intervals, only the two crossed values occur. If both occur there, fix an occurrence of either crossed value; the other value may then occur only in its start-neighborhood, a third interval of at most \(2M+1\) slots. If only one occurs outside the first two intervals, no third is needed. Hence one normal pair \((A_*,B_*)\) occurs everywhere outside at most three cyclic start intervals of span at most \(2M\). The exceptional A and B coordinates are each contained in at most three intervals of this span, since their actual slot indices are fixed translations of the starts. The normal region is nonempty by (2).

## 5. Quarter-period exact completion

The two actual short directions now have prices \(d_+=\Delta\) (A to B forward) and \(d_-=s-\Delta\) (B to A forward). For each \(D_u=2^u D_0\), \(u=2,3,4,5\), the respective complementary long prices
\[
                        e_{u,\pm}=D_u-2H-d_\pm
\]
are positive and congruent to \(d_\pm\pmod{s}\), because \(2H\equiv2\Delta\pmod{s}\) and \(4\Delta=s\). Thus each complement is an actual forward arc of the same orientation type.

Every short arc of either type has at least one normal coordinate. Otherwise take, for example, its complement with \(D_u=4D_0\). At most \(6(2M+1)\) of the long starts have exceptional A or B, using the two translated exception sets in §4. At most \(4M+2\) starts meet the given short arc (the long price is less than \(4Ms\), the short price less than s). Since \(N\ge80M>6(2M+1)+4M+2\), a disjoint normal pair exists and the two actual arcs would be forbidden.

If both tracks have an exceptional site, choose x on A and y on B. Both short arcs incident to x have normal B labels and their union I has length s, excluding y. The long forward type from A to B, anchored at y, extends backward; the reverse type from B to A extends forward. Their respective largest prices are below \(32Ms\), so the gap between these maximal arcs from y is greater than \(sN-64Ms\ge16Ms>s\). As in §3, at least one of these two directions avoids all of I, since y is outside I. Choose that direction, and thus its compatible short type, for all four choices of \(D_u\). Their corresponding real A endpoints are separated in cyclic slot distance by at least \(4M\) (the first price separation is \(4D_0\)), because their whole spread is below \(N/2\). At most three endpoints can lie in the three exception intervals for A, each of span at most \(2M\). The fourth supplies a normal A, exceptional B record disjoint from I. Compare it with the short arc of the corresponding type incident to x, which has exceptional A, normal B. Their disjoint real price is exactly the dyadic \(D_u\), contradiction.

Therefore also in the quarter-period case one track has a globally constant lower label. Its actual ancestor descends with **zero loss of slots**. The proof did not suppose that the two ancestors have equal heights.

## 6. Linear radial circumference bounds

The descent licenses apply to actual periodic **cycle** tracks; they are stronger in this setting than the earlier exponential window descents on paths.

**Two-track consequence for arbitrary even cycle lengths.** For s=2 the half-period condition \(s\mid2H\) is automatic at every pair of positive heights. The least power D is \(<4H+4s\le8r+8\). Thus \(L\ge160(r+1)\) ensures \(L=sN\ge20D\) throughout. A descent at every step would eventually bring some ancestor to height zero, where it cannot be common to \(N>1\) distinct actual leaves. Consequently any exact-sphere cycle admitting two period-two tracks with distinct incomparable common ancestors satisfies \(L<160(r+1)\).

In particular, let h be the height of the actual lowest common ancestor z of *all* C sites. If \(L>6\cdot2^{\lfloor\log_2 h\rfloor}\), the cyclic shifts of Pass 778 applied below z give a constant child on each class modulo \(g_h=\gcd(L,2^{1+\nu_2(h)})\). If \(g_h=1\), this contradicts the definition of z outright. If \(g_h=2\), the two children must differ by the same definition, giving the two-track consequence. Thus when h is odd, cycles of **all** lengths, including those divisible by four, satisfy the linear bound. Whenever the actual top child palette has period two (even if the arithmetic permits a larger period), the same theorem applies. Pass 778's stronger \(6r\) cap for \(\nu_2(L)\le1\) still stands.

**Four-track consequence with at least three distinct ancestor names.** Now s=4, and choose three residue tracks at mutually incomparable common ancestors. At every stage consider their current heights. An opposite pair of residues (distance two) is eligible for half-period descent when the heights have equal parity. An adjacent pair (distance one or three, rotating the ordered roles to make gap one) is eligible for quarter-period descent when the heights have opposite parity. Among any three residues modulo four some pair is eligible: one pair is opposite, and if neither adjacent pair is eligible, their parities agree, hence the opposite pair also agrees in parity and is eligible.

Every half-period step requires \(L\ge20D\), with \(D<8r+16\); every quarter-period step requires \(L\ge80D_0\), with \(D_0\le4r\) since H≤2r. Thus the common sufficient requirement \(L\ge320(r+1)\) covers both cases. Repeatedly descend an eligible pair, preserving the three actual incomparable ancestors, until some chosen ancestor has height zero on all N distinct track sites, impossible. We obtain
\[
 \boxed{L<320(r+1)\quad\text{for any such three distinct four-period tracks.}}
\]
This applies when the actual top class modulus is four and at least three distinct child names appear. It also applies to arbitrary older ancestor configurations admitting these three incomparable tracks, without claiming that every cycle does. Compared with the exponential earlier track proofs, the linear bounds here are a genuine improvement made possible by cyclic closure. Both inequalities are independent of graph order and degree.

**Remaining obstruction.** The genuine four-period child palettes A,A,B,B and A,A,A,B with only two common nodes are not covered by the three-incomparable-track theorem. Descending one of two tracks initially sharing an ancestor may leave the other track comparable with it, invalidating the disjoint tree-join premise. We have not silently promoted those palettes to three incomparable nodes. For still larger periods the compatibility conditions may fail after descent. Also a long arbitrary sphere *path* need not have a cyclic closure, and these exact cyclic arguments cannot be applied to it. No general ball expansion, new numerical radius floor, unrestricted ceiling or proof is claimed.

[Arithmetic and actual cyclic arc controls](check_pass_779.js), [receipt](check_pass_779.txt) verify the half-period odd-cycle arithmetic, all complementary-price orientation and separation conditions on the stated ranges, and all 32 three-track parity assignments. These exact checks concern index geometry, not a counterexample graph census or end-to-end Lean proof. Native Dot compute only.
