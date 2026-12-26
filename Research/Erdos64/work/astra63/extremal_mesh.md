# Extremal geodesics have simultaneous small three-contact passages

Keep the finite-ratio assumption and all inputs of [the threefold comparison](geodesic_threefold.md). Work on **any** sequence realizing the asymptotic minimum \(\lambda\), with a chosen geodesic P. As there, pass to subsequences when necessary. A mesh estimate below means an additive error in the number of edges. It implies no exact congruence.

## Statement

There is a collection of intervals of P, with only consecutive ones meeting and total overlap length \(o(d)\), whose lengths \(r_i\) tend uniformly to infinity, with
\[
          \max_i r_i=o(d),\qquad \sum_i r_i=d-o(d).
\]
For each we can independently choose a passage through its own three-contact piece \(W_i\). The passages avoid P internally and are pairwise disjoint except at possible prescribed successive joins. They concatenate with fixed P connectors on one simple path. Within \(W_i\) the specified terminal pair has distance \(r_i+o(r_i)\), maximum \((\lambda+o(1))r_i\), and at most three sites in the whole graph \(W_i\) lose a host incidence. The two leads together cost \(o(r_i)\). These are the exact straddling records of the preceding proof with both arms tight, so their corresponding **other pair** v,w has the extra dyadic-free two-edge return. The lead at the entry may have zero length. One may choose any of the terminal paths in \(W_i\), including a consecutive pair by [the spare unit lemma](spare_unit.md).

In particular every P interval can be traversed, without touching P elsewhere, at any price between its span and \(\lambda\) times its span **up to \(o(d)\)**, uniformly in the interval and price. Disjoint intervals can use this simultaneously, with the stated error per interval. On an extremal W of the preceding proof, the extra two-edge return therefore produces physical simple cycles within \(o(d)\) of powers of two in the **augmented folded graph**. No lift of that return to the original host is needed or asserted. The main issue is the remaining integer error.

## Free orientations and the accounting identity

First fix \(\sigma>0\) as in that proof. A straddling record with **both** inequalities (2) there is called free. The two spans are comparable within a fixed factor depending only on \(\lambda\). To see this, let the larger be R. Each price is at least \(c/2\), so each span is at least \(c/(2(\lambda+1))\) and \(t=o(R)\). A cycle in W through u and the far contact has length at least \(2R-o(R)\). Thus the price of the near arm is at least \(R-o(R)\), as in the physical facts. Both spans are much larger than \(D^{1.01}\) for growing D.

We can assign either arm in **any** free record. The other on-P records receive the rich and ordinary assignments of the threefold proof. We may omit whole sections of total length \(o(d)\). The maximum escaping section length is \(o(d)\). Indeed at \(D\ge d^{.99}\) any on-P record with both labels there gives \(b\ge c/2\gg d\). Otherwise in such a section two records must share an off-P label, since \(dD^{-.08}=o(D^{.97})\) there. Their private arms give a proper return costing more than b, also impossible.

Use the same short-section and ordinary partner discards and the same minimum subcover as before. Write J for the sum of selected nonfree spans, O for the total overlap length between consecutive selected spans. In the overlap charges of the previous proof retain half the baseline contribution for O, charging the other half when needed for ordinary assignments. Thus for some constant \(\xi>0\) the price on the components of V is at least
\[
              \lambda |V|+\xi J+\xi O-o(d).
\]
Free assignments need only their basic ear. They can never be ordinary partners, since partner pools use only ordinary records. The same bound holds by component. Install the off-P returns of the preceding proof with selected radius sum T. On dropped components the combined J and O costs are at most three times their length, by overlap multiplicity. Decrease \(\xi\) to at most \(1/3\). The same payout then yields
\[
           d-|V|\le(2+4\eta)T+o(d),\qquad
           b\ge\lambda d+\xi(J+O)+T-o(d).
\]
Consequently
\[
                     J+O+T+d-|V|=o(d).                         \tag{1}
\]
This holds for arbitrary choices in a contrary sequence, including assignments depending on that sequence.

## No positive mass of large free starts

For any fixed \(\epsilon>0\), the sections containing even one free record with larger span at least \(\epsilon d\) have total length \(o(d)\). Suppose otherwise, and choose one such record in each. Both spans are at least \(h d\) for some \(h>0\). There are two chosen starts \(a_1<a_2\) with
\[
             \tau d\le a_2-a_1<h d/2
\]
for a fixed \(\tau>0\) on a subsequence. Indeed partition the line into boundedly many bins of width at most \(hd/3\). One bin holds starts of sections of total length \(\Omega(d)\), and the sections are disjoint with maximum size \(o(d)\).

Assign the **right** arm of the first and the **left** arm of the second, giving the two intervals
\[
                    [a_1,r],\quad [l,a_2],\qquad
                    l<a_1<a_2<r .
\]
Their three sublengths are all \(\Omega(d)\). Drop the two chosen sections from further bookkeeping, retaining these two assignments separately. This omits \(o(d)\) total length. Retain also the two intervals in V when the short-section and partner discards are made. Their lengths tend to infinity and their starts are not used as partners. They use private off-P supports. The accounting (1) still applies, since the two removed sections already have negligible length.

Orient all other free records with starts strictly to the left of l to the left, and all with starts strictly to the right of r to the right. **Inside** \([l,r]\) drop all other free assignments, keeping all nonfree records there as before. The accounting needs one clarification. The only sections where a dropped free record could matter for coverage meet \([l,r]\), already in V with a component of length at least \(r-l\). Thus they can be treated as covered outright, even when the nominal short-span cutoff for an exceptionally large D might be bigger. Their protrusions across the two ends together cost \(o(d)\), and they are never used in the off-P selection. All other sections retain the original bookkeeping. This proves (1) for these choices too.

Now if both prescribed intervals are selected their overlap contributes at least \(\tau d\) to O. If one is omitted, the portion unique to that one inside \([l,r]\) must be covered by nonfree intervals, contributing \(\Omega(d)\) to J. Both conclusions contradict (1). This proves the assertion. Using the two real assignments separately avoids treating their reversal as an ear disjoint from P.

## Passing to small simultaneous passages

Discard those sections for \(\epsilon\downarrow0\) sufficiently slowly, so the total length discarded is \(o(d)\). Apply (1) on the rest. The surviving selected free intervals have maximum size \(o(d)\), and cover \(d-o(d)\). They are a chain in each component with only consecutive meetings. Use all the free ears in order with a reversed P section on overlaps and ordinary forward P on gaps. On a point contact use the single joining site. The connectors are disjoint except at allowed joins by strict endpoint order and the absence of nonconsecutive meetings. Each ear is internally off P and the record interiors are private, so **every** choice within each W works simultaneously. The sum of connector lengths is \(o(d)\). No independent reversion of one ear to P in the presence of overlapping neighbors is asserted.

Let \(\sigma\) also decrease to zero sufficiently slowly. The two distance and maximum estimates and the short leads now follow as in the equality case of [threefold](geodesic_threefold.md), uniformly for the selected records. All orders of these pieces are strictly below N since the rest of P is missing. Terminals of W have degree at least two and there is at most one other bivalent, so the unit assertion holds.

Inside any interval take just the wholly contained selected intervals, charging at most four times the maximum length at the endpoints. Use the same chain prescription between them. Connector costs and the corresponding uncovered lengths are still \(o(d)\). Start with all minima and take maxima one at a time. The range extends from the span up to \(\lambda\) times the span within \(o(d)\), with jumps \(o(d)\). This proves the claimed mesh estimate.

## What a dyadic-free return now costs

Consider the pair v,w with a two-edge return from the threefold proof as a new extremizing sequence, and let d be its distance. In this case the simultaneous passages above **cannot** all be small on the scale \(d^{1-\epsilon}\) for any fixed \(\epsilon>0\). More precisely order their widths \(w_i\) (maximum minus minimum) decreasingly. For
\[
       J=\left\lceil\exp(K\sqrt{\log d\log\log(4d)})\right\rceil
\]
with an absolute K sufficiently large we must have
\[
                 \sum_{i\le J} w_i\ge(\lambda/2-1)d-o(d).       \tag{2}
\]
To see this, retain all the fixed connectors and add the two-edge return. Each menu has a unit and the cardinality bound of [length rank](length_rank.md), since it has at most three under-degree sites. Apply [integer amplification](menu_amplification.md) with \(B=O_\lambda(d)\) to obtain a full integer interval from \(d+u+o(d)\) to \(\lambda d-v+o(d)\), for nonnegative losses u,v totaling at most the sum in (2). The extra two edges are absorbed in the \(o(d)\). If the interval reaches twice its left end it contains a dyadic, hence \(2u+v\ge(\lambda-2)d-o(d)\). This proves (2). In particular for every fixed \(\epsilon>0\), a positive fraction of the span sits in intervals of length at least \(d^{1-\epsilon}\) even though the largest interval has length \(o(d)\). This is the scale concentration an exact interpolation proof must confront. Written argument under the stated inputs. No new kernel replay.
