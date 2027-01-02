# An order-free packing bound from the right exits themselves

2 January 2027 UTC. This strengthens [SlabPacking](SlabPacking.md) by removing the dependence on the ratio of terminal distance to working scale. The key point is that a successful band produces many new separated physical sites, and the routes to them still belong to the original low family.

## 1. Statement

Let G be a connected simple dyadic-free graph of order at most the one-defect cutoff N. Let s,t be distinct vertices at distance d, z the count of sites of degree below three. Suppose every site lies on a simple s,t path costing at most \(d+k\), and no price from \(d+k+1\) through \(d+k+W\) occurs. Put \(A=10^8\) and use an integer L with
\[
                       10^{40}(k+1)^2\le L,\qquad
                       100 A L\le \min(d,W).
\]
Any collection of sites at pairwise graph distance greater than \(100L\) has size
\[
                             \boxed{O(1+z/L).}                 \tag{1}
\]
The constant is absolute and effective. At **strict** order below N, on the finite computer-assisted site-deficit input in [CompactExterior §1](CompactExterior.md#1-a-connected-representative-for-any-contact-list), one may replace \((k+1)^2\) here and throughout by \(k+1\). This stronger version has no asymptotic signed-input dependency. The elementary quadratic version uses only the previously specified finite arguments.

## 2. Stop at a fixed multiple

Write \(M=AL,\ r=M/1000=10^5L,\ b=\lfloor L/10^7\rfloor\). Start with a maximum-cardinality collection at the separation of §1, of size n. From the initial screening in SlabPacking §3 remove at most two sites near the poles. Use the same bins of initial h values of width L, the same choice of orientation and one actual low path through each remaining site. Use the initial length L, the same failure criterion and the same first reset to \(i=x-4k-1\) at an initial success.

Make **no further resets**. Increase the upper end j from there by b at a time, until the first failure or until reaching \(J=\min(d,i+M)\). A successful final stage has \(J=i+M<d\) and at least \(M/200\) pairwise vertex-disjoint right exits. Here and in what follows the entire cap proof of SlabPacking §2 works through length \(6M\) since \(W\ge100M\).

Here are the detailed checks of the changed scales.

* The first reset still leaves length at least \(L/1000\). The number of earlier exits carried as guards is at most \(2\cdot10^{15}\), since \(M/b\le1.01\cdot10^{15}\). Their total guard-site budget, at most \(4\cdot10^{15}k\), is below b. The blocked-position count at each extension, including the P-visit loss, is at most \(5b+5k+6\), less than \((J'-i)/200\) at the current candidate upper end \(J'\). The right-exit count and the availability of a start at least \(4b\) before the preceding upper index follow as in SlabPacking §3.
* At a failure of upper index J the current list still protects every position in \([i+2b,J-2b]\), unless it is an initial failure. All its guard sites are within \(2k\) of earlier starts of indices at most \(J-4b\). At a success at \(J=i+M\) the list protects through \(J-b\). Only one list after the first reset is used.
* For any second initial site of the same initial bin and orientation, the initial clearance in SlabPacking §4 is unchanged. The proof of (6) there gives \(d_G(P_y,P')>2k\) for \(i_0-3L\le y\le J-3b\). This proof does **not** need close upper indices. It only uses the second site and a whole low reference through it. It applies with any such reference \(P'\) regardless of what choices would occur along it in the propagation algorithm. In particular it applies at a success to **every** other low reference through another site of the initial bin, read in the same direction.

## 3. Charging all failures

Use SlabPacking §§5–7 on the failures, grouping by initial bin, orientation and final bins of length b. The exclusion of connections in §5 now uses the enlarged height range \([J-2M,J+2b]\) for a noninitial failure. The proof there still uses the final fixed lower end i, so its upper-minus-lower allowance is at most \(M+3b\) before clipping. At an **initial** failure retain the old lower clearance \(i_0-2L\) when possible. If the other failed band of the same group is much longer, the following detail is needed.

For an initial failure, the target's starting index is \(i_0=J-L\). For another reference in the same original bin, the other initial lower index is at least \(i_0-L\) (the reflected bands obey the same bound). That lower index never decreases. Therefore the h values on the two actual tests and their boundary endpoints in SlabPacking §6 are at least \(J-2L\) in this case. In particular they lie strictly above \(i_0-2L\), so the initial-failure proof in §5 still applies. The larger range is required only for noninitial targets.

The proof of the two boundary lists now gives the same \(H/25\) total charge with \(H\) the sum of the failing lengths in each group. No lower bound on l was lost. Hence the sum of those lengths is at most seven times the actual number of low sites in the union of the group's height ranges. The union lies within a fixed distance \(3M\) in h coordinates of its initial bin, or the reflected bin at reversal. For each direction there are at most \(5+7M/L\) initial bins for which a given low site is counted (at reversal use \(h_{\rm rev}=d-f\) and \(|h-f|\le k\)). At a fixed initial bin the possible final bins number at most \(5+3M/b\). All these are absolute constants. Thus there are \(O(z/L)\) failures in the entire initial collection, with no factor depending on d.

## 4. The new sites of one success

Fix a successful P. From its final right exits keep those beginning at x with
\[
                            i+r\le x\le J-r .
\]
There are at least \(M/400\) of them, since the permissible starts were between i and \(J+k\). They are pairwise vertex-disjoint, including their final sites. On each take the first points of f values
\[
                         H_1=J-3r/4,\qquad H_2=J-r/4 .
\]
Both are attained by unit changes of f. The prefix of an exit through either chosen point is on a true low reference that still visits the initial site of P. Indeed follow P to x (which is after the initial site, since \(r\gg L\)), then use the whole exit and a shortest tail from its last site to t. The tail has increasing f values greater than J after leaving the exit. P through x misses it. The path is simple and costs at most \(d+2k\), so by the gap it costs at most \(d+k\). This works individually for every exit.

We claim at least \(M/1000\) points on **one** of the two indicated levels can be kept at distance greater than \(100L\) from P and pairwise at distance greater than \(100L\).

First, two prefixes belonging to different exits cannot be joined off P at high sites as follows. Use prefixes ending at either chosen level. Suppose a joining path missing P meets both prefixes at heights at least \(H_1-200L\) and has all sites in
\[
                           H_1-200L\le h\le H_2+200L .
\]
Trim that path between consecutive hits of the two different prefixes, retaining only those prefix portions up to the hits. Join them to the two outer P flanks in the band, traveling from the earlier P start to the later one through the new path. This is a simple crossing, since the two exits were disjoint and the join misses both prefixes internally. All its inner sites are in the open band. The reversed prefix from its high hit at h value at least \(H_1-200L\) to the later P start at index at most \(J-r\) loses more than k units of f progress. This contradicts the band cap.

For each sampled point within \(100L\) of P choose an approach of at most \(100L\) steps, trimmed at the first P hit. Use its last meeting with its own prefix to give a simple return from its start x to a P position y, with
\[
                         H_j-100L\le y\le H_j+100L+k .
\]
Indeed h at the sample is between \(H_j\) and \(H_j+k\), and the f value at the hit differs from its index by between zero and k in the indicated direction. The entire connector after the sample has h between \(H_j-100L\) and \(H_j+100L+k\). It cannot meet any other retained prefix internally by the preceding paragraph.

At most one exit can have **both** sampled points within \(100L\) of P. For two, use the first level on the exit with earlier start and the second level on the other. The two short approaches occupy disjoint height ranges. Their returns are internally disjoint by the high-join argument. The real indices satisfy \(x_1<x_2<y_1<y_2\). Use the first return, reverse the P segment from \(y_1\) to \(x_2\), then take the second return. Together with the two outer P flanks this is a simple crossing, whose backwards portion alone has excess greater than k. Indeed \(y_1-x_2\ge r/4-100L\), and its f drop is at least \(y_1-x_2-k\). This is impossible.

Thus on one level at least \((M/400-1)/2\) samples miss the \(100L\)-neighborhood of P. Any two at distance through \(100L\) would have a joining path as above, since such a path cannot hit P and stays in the indicated high range. This proves the claim.

## 5. Different successes cannot use the same new neighborhood

Consider two different successful references P and \(P'\) of the same initial bin and orientation. Their full final upper indices J and \(J'\) differ by at most \(3L\), since the first reset lower indices were within their respective initial bands. Take one of the new points of each. Suppose they are at distance through \(100L\). Use the low reference through the **second** initial site and its sample supplied in §4, up to that sample. Continue by the short connection and then back along the first exit from the first sample to its start \(P_x\).

We check this walk against the fixed-left protection on P.

* The other reference prefix has index and h upper bound \(J'+k-r/4\le J-20{,}000L\), by its final sampled f value and the fact that this is a low reference. By §2 it meets P only at positions earlier than \(i_0-3L\), and misses all its last-list guards.
* The connecting path misses P, since the first sample has distance greater than \(100L\) from P. The backwards exit misses P up to its terminal x. Both have h strictly below J and above \(x-3k-1\) (for the connector use \(H_1-100L\) and \(x\le J-r\)). Choose the protecting exit of (3) in SlabPacking for x. Its own start is at most \(x-b\), so all its guard sites have \(h\le x-b+2k\). Neither of these two parts can hit that guard.
* Trim after the last \(A_i\) hit and erase loops. This gives a path from the low side to \(P_x\) missing P internally and missing \(B_J\). The first-hit rule in SlabPacking §2 applies with the larger upper end J to the protection of x. It forces a hit of the very guard just excluded.

This contradiction proves separation across the successes of that group. It did not require a common selection of the two low continuations beyond their sample points.

## 6. Count at the original scale

Keep one orientation and one residue class of the initial bin index modulo \(10A\), retaining at least a fraction \(1/(20A)\) of all successes. Sites produced from different kept bins are at distance greater than \(100L\) by their h values. Indeed each new point is within \(2M\) in height of its initial site, also after accounting for reflection, whereas different kept bins were separated by at least \((10A-1)L\). Within one kept bin use §§4–5.

If the original number of successes is u, the new packing has size at least
\[
                          \frac{u}{20A}\frac{M}{1000}
                                      =\frac{uL}{20000}.
\]
By original maximal cardinality this is at most n. Thus \(u\le20000 n/L\). With the two endpoint exceptions and the \(O(z/L)\) failures, absorption proves (1).

### Scope

The maximum used here is for pairwise **metric separation** in the low graph. A long list of pairwise disjoint routes in that graph need not give this separation. Conversely the new paths need not remain disjoint as far as t. The proof measures the particular high samples and uses the whole low-reference alternative only when excluding a second meeting. This is why a high-degree common end does not invalidate the amplification.
