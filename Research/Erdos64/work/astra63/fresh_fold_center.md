# Pairing the new arms away from every old label

This finite comparison complements [batch retargeting](batch_retargeting.md). It chooses a fresh rather than an actual target. It costs a site, which can be paid by a single shaved lead independent of how many other sites participate. Its main feature is that a forced cycle **cannot** use just one new arm, unless a separate additional connection to an old defect is explicitly made.

## Eligible records

Use a host A with one of the following licenses.

* H at the actual one-defect minimum N with the edge-count tie-break and the genuine defect q.
* G at the unrestricted minimum m with the edge-count tie-break.

Use k at least two disjoint physical sides in [the notation of fold reattachment](fold_reattachment.md#hypotheses-and-accounting). At each entry \(v_i\) of degree three, take its remaining neighbor \(w_i\) cubic and distinct from the labels and q. Put \(\sigma_i=1\) at these records and 0 at degree-four entries, where \(w_i=v_i\). Delete all their \(S_i\). Require that the \(w_i\) are distinct, are not labels of the family, and are retained by this deletion. Require that all label sites are retained and stay at degree at least three, including after all repeated losses. Take disjointness of the open sides and their entries, with no incidence between open sides. The true exterior R has exactly the extra bivalents \(w_i\) besides q when present. Write \(P_{ij}\) for its simple \(w_i,w_j\) price menu, with \(w_0=q\) when needed. No virtual marker is used.

Each \(F_i\) is the successful simple dyadic-free two-pole coalescing the two exit ends with no duplicate incidence. Its terminal menu is \(L_i\), with unshifted prices from \(v_i\). Put \(t=\sum_i\sigma_i\). The original prices of the arms from the exterior starts are \(L_i+\sigma_i\), with the actual label determined by a chosen passage.

## A single order saving on the whole list

For **any** permutation \(\pi\) of the k donors and any \(j_i\in\{0,1,2\}\) with \(\sum j_i\le t-1\), some pair \(i\ne j\) has
\[
                (P_{ij}+L_{\pi(i)}+L_{\pi(j)}+j_i+j_j)
                                 \cap\mathcal D\ne\varnothing .       \tag{1}
\]
Here \(\mathcal D=\{4,8,16,\ldots\}\). This is valid at either license. It places a **single simultaneous** constraint on prices from the exterior missing all the arms.

To prove it, take a fresh center h. Between h and \(w_i\) insert the two-pole \(F_{\pi(i)}\) with lead costs zero (identification) or one (unit edge) adding to \(j_i\). Every portal in R is repaired. The center receives at least k incidences and for \(k=2\) at least one arm has charge zero, so h has degree at least three. There are no duplicated edges. The donor terminals have no internal edge to one another and all the interiors are private. The changes in order and edge count are, respectively,
\[
                      1-t+\sum j_i,\qquad -t+\sum j_i .
\]
Indeed the removed order is \(\sum_i(|F_i|-2+\sigma_i)\) and the removed edge count is \(\sum_i(|E(F_i)|+\sigma_i)\). Thus there is strict order decrease or equal order and strict size decrease. No auxiliary tie-break is needed. Each internal cycle is old in R or in one of the F's. A crossing cycle must use h, and it traverses two different arms and one actual path in R. Conversely all these choices concatenate simply. This gives (1).

In particular whenever the two indicated records alone qualify and one entry is cubic, their common exterior after deleting those two sides has a price completing \(L_1+L_2\) with every shift from 0 to \(\sigma_1+\sigma_2-1\). At two cubic entries this supplies both shifts 0 and 1. The physical sum with the actual labels would have shift **two**.

## When no matching choice works at the true prices

For a fixed family use the identity donor placement and put \(A_i=L_i+\sigma_i\). If there is **no** hit of \(P_{ij}+A_i+A_j\) for any pair, then for **each** cubic-entry i there must be some other j with
\[
                          D+1\in P_{ij}+A_i+A_j .                \tag{2}
\]
Indeed charge every arm at its true lead count except i, where one lead is removed. Any witness of (1) uses i. For every concrete realization of (2), no one chosen value in these three sets can be lowered by one within the same set. More generally no independent changes of the three chosen prices can have total minus one. This is an exact extremal-position requirement. If the three sets happen to be intervals, all three chosen prices are their minima. The absence hypothesized here is stronger than the absence of an actual same-label lift. Distinct choices of i can yield different j and different D.

One can test the **true** charges at H when \(m\ge N+2\). Add a single edge from the new center to q and keep all \(j_i=\sigma_i\) with the original placement. This graph has minimum degree at least three and order \(N+1<m\). Any forced cycle either realizes (1) at these true costs or satisfies
\[
                           (1+P_{0i}+A_i)\cap\mathcal D\ne\varnothing
\]
for some i. In the two-arm case the path can use q internally, since the new edge at q is unused. The same test applies to an auxiliary physical full two-pole of order at most \(N-2\) when its two original bivalents survive the deletion unchanged and the other conditions remain true. Connect **either** one of them to the new center, leaving only the other defective. This latter use has a genuine smaller order. It gives no conclusion at an untested order in the one-defect class.

## Limit

A hit with two arms does not by itself align their actual labels. If a common real label can realize both unadjusted prices at the original assignments and the chosen R path avoids that label, the true-charge hit gives a physical dyadic in A. The test permits other label assignments or a path contaminated by that label. Nor does a shaved lead in (1) disappear when returning to the original order.
