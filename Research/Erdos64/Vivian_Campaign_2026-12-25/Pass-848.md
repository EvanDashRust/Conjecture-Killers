# Pass 848 — distributed arbitrary-tip lists force a small real hub set

**New structural dichotomy.** Pass 845 needed a global matching for multi-bin ownership sorting; Pass 846 handled arbitrary multiplicity only with ownership and monotone order premises; Pass 847 removes strict zero-saving reversals from the two-rail case and isolates positive reversal incidence. We now remove *all* those incidence/order assumptions from the distributed marked-set reduction. The necessary exception is explicit: a cheaply saturated list must send many private bounded-price power arms from distinct actual rail sites to a small set of real marked labels. If the bins are ambient geodesics, the exception is impossible. For arbitrary longest paths it detects actual metric compression, not yet an unrestricted ceiling.

## 1. General physical setup

Let Q be a true longest terminal path with no attainable terminal saving in (W,H), for integers W≥0, H>2W and H≥10. Choose disjoint closed physical bin intervals, each of at most floor(H/5) sites, on Q, not necessarily covering Q. The records are distinct private powered ears (powers including 1,2) between actual bin sites, with pairwise disjoint open interiors off Q and no Q edges; no duplicate physical direct chord. Actual tips may repeat without bound, there may be same-bin ears, and no order assumptions are made.

Write n for total bin sites, m for the record count, h for actual sites incident to no record, J for the number of occupied unordered *different-bin* pairs, and K_b for the number of bins. All counts of uncovered sites refer to actual coordinates, not a compressed or relabeled path.

Let A≥1 be a supposed upper bound on the average truncated price:
$$
 \sum_i\min(p_i,S)\le Am.
$$
Take C=C_(2A), S0 from the **zero-reversal arbitrary-tip theorem of [Pass 847 §4](Pass-847.md)** at mean 2A. Put \(M=\max(7,\lceil1000A(C+1)\rceil)\) and \(T=W+4M+2\). Assume \(S\ge\max(M,S_0)\) and \(m\ge1000(C+1)(1+h+J)\).

**Theorem.** There is an explicitly constructible set B of actual bin sites with
$$
 |B|\le40(M+1)(J+1)(1+W)
$$
such that more than \(m/(100(C+1))\) distinct powered ear records of price at most M have at least one actual tip in B.

This is not merely a maximum degree conclusion. The marks are chosen by the local geometry, so the union of all exceptional incidences is charged to a specified sparse physical set when J is bounded and W=o(m).

## 2. Mark same-bin ears and positive reversals

Remove prices>M, at cost at most Am/M records. Every operation choosing witnesses or marks below uses this bounded-price list (before excising the marked records).

For same-bin ears, longestness and dyadic-freeness give positive saving s=span−p, so s≤W. Use Pass 845 §2's greedy largest-span choice of disjoint closed intervals. Their savings can act simultaneously, hence summed saving at most W and summed span at most (M+1)W. Mark each selected interval enlarged by its span in both directions, restricted to bin sites. This costs at most 4(M+1)W marked sites and meets *both* tips of each same-bin ear. The selection's intervals, not the whole list's endpoints, must be disjoint, so this marking proof does not assume a matching. We do not count one record per marked site.

For each occupied different-bin pair, orient the two bins toward their intervening middle. All strict inversions have nonnegative savings by longestness, and their saving is below H because the sum of the two bin spans is <2H/5. Therefore every such saving is ≤W. Use Pass 847 §5's positive inversion box marking, in this pair's bounded-price list: the disjoint selected boxes have total span at most (2M+1)W, and marking the enlarged boxes meets a tip of **each record involved in any positive inversion**. The mark cost for each pair is at most 8(2M+1)W. Different records at one marked tip may be numerous; they remain actual records, not separate copies of the tip.

## 3. Extreme witnesses rather than ranks: order arbitrary multiplicity

This is the new multi-rail extraction. For every occupied pair (I,J), look at the minimum and maximum source coordinates among its bounded-price records in I, and choose one actual witness ear at each extreme (any one when there is a tie). Mark the first T coordinate sites starting at the minimum and the last T ending at the maximum, restricted to I. Also mark the **opposite actual tips in J of the two chosen witnesses**. Do the symmetric operation starting in J. This marks at most 4T+4 sites per pair, regardless of how many records share an endpoint.

After deleting all records incident to the union of marks, any surviving record in this pair admits its earlier and later extreme comparison witnesses in either bin, each at coordinate separation at least T, and crucially with **different opposite tips**. The latter holds because the opposite tips of the extreme witnesses were marked. The witnesses themselves are still physical paths in Q's host, even if their records were deleted from the main list. When choosing a comparison on the earlier side, the opposite endpoint cannot be in increasing original Q order: distinct endpoints in both bins would alternate and give two-ear saving at least T−2M>W, less than H. Hence within each such comparison pair the opposite coordinates are strictly reversed.

Now take I with two different ownership labels J<K. If J,K lie on the same side of I, any strict coordinate occurrence of J before K violates the claimed reversed label order. Use the earlier J extreme and later K extreme to give JJKK in I with strictly different tips in each target bin. If J<I<K, the proscribed strict occurrence is K before J, and the analogous choice gives KKJJ. In all three positional cases these four **actual** records have eight distinct tips (the comparison above ensures this even with arbitrary multiplicity elsewhere). Their ranks are exactly those of Pass 845 §3, with ears (1,6),(2,5),(3,8),(4,7) on the eight sorted tips. The simple route
$$
 1\to6\ \stackrel{Q}{\to}\ 7\to4\ \stackrel{Q}{\to}\ 5\to2\
 \stackrel{Q}{\to}\ 3\to8
$$
where unlabeled arrows are the ears, has saving at least 2T−4M>W and less than 3H/5. This is prohibited. Neither a coincident removed tip nor a fictitious path through an identified vertex is used. Equal source coordinates of surviving records are allowed: no strict coordinate order is inferred there.

Thus surviving ownership groups in I have *weakly* decreasing order among labels before I, then weakly decreasing order among labels after I. Their actual minimal closed hulls have disjoint interiors and can share only boundary sites. This establishes the needed weak ordering from arbitrary initial ownership, by physical marked-site deletion instead of an a priori rank/multiplicity restriction.

## 4. Total marks and the actual zero-reversal reduction

The union B chosen by §§2–3 satisfies
$$
 |B|\le4(M+1)W+J\{4T+4+8(2M+1)W\}\le40(M+1)(J+1)(1+W).
$$
Let \(\tau\) be the number of bounded-price records incident to B. Remove all these records once. The total records lost, including high prices, is \(e\le Am/M+\tau\).

Every remaining record is between different bins; its ownership hulls are weakly ordered by §3; and each strict reversal within its pair has saving zero by §2. For each nonempty pair take its two true minimal physical rail intervals, without compressing holes or moving endpoints. Denote its record count m_j and number of interval sites with no incident record of this pair by h_j. Distinct pair-hulls in a bin can meet at a boundary only, which is a tip of both groups. Hence uncovered sites are not double counted on the boundary. An uncovered site in a pair's hull cannot be a tip of any other surviving pair; it was either originally uncovered or a tip of a deleted record. Consequently
$$
 \sum_j m_j=m-e,\qquad \sum_jh_j\le h+2e.
$$
This remains true with arbitrary repeated tips; h_j is an uncovered-site count, **not** the rail length minus twice the record count.

Discard residual pairs with m_j<C(1+h_j), losing at most C(J+h+2e) records. If \(\tau\le m/(100(C+1))\), the total deletion mass is at most
$$
 (1+2C)Am/M+(1+2C)\tau+C(J+h)<m/2
$$
by the chosen M and the hypothesis on m. Every remaining pair satisfies the zero-reversal arbitrary-tip theorem of Pass 847 at threshold 2A, so its actual truncated sum is >2Am_j. Combined over more than m/2 records, this contradicts the assumed total. Therefore \(\tau>m/(100(C+1))\) as asserted.

This is not an assumption that the full graph is cubic, that any record is a bridge, or that all the remaining records form a matching. In particular the proof uses the new Pass 847 arbitrary-tip theorem *after* the genuine rail ownership recovery.

## 5. Convert the marked incidence into distinct outside sites

Now suppose Q lies in the true vertex-minimal one-defect dyadic-free minimum H of order N. The number of distinct vertices in any of our projections is at most N. For any fixed powered price p≤M, project ears of that price onto their actual tip pairs. This is a simple dyadic-free graph: duplicate pairs would yield a cycle of length 2p, or a duplicate direct chord; a dyadic projection cycle of length D lifts through its distinct private interiors to a simple physical cycle of length pD. Strict-sub-N projections are 2-degenerate by minimality; at order N, deleting a vertex and bounding its lost incident edges gives at most 3 times the number of vertices in edges. This is only a projection count, not an alleged lifting of arbitrary multigraph cycles.

Let \(L=1+\lfloor\log_2 M\rfloor\), \(b=|B|\), and let U be the distinct actual tips outside B of bounded-price ears incident to B. All such arms have their other real tip in B. For each p there are at most 3b internal B records (the factor 3 also covers order N), and at most 3(b+|U|) cross records. Thus
$$
 |U|\ge {\tau-6Lb\over3L}.
$$
If J is bounded, h=o(m), W=o(m), and the average truncated price stays bounded at sufficiently large fixed cutoff, the marked set satisfies b=o(m). The theorem forces \(|U|\gtrsim_A m\). This is a positive fraction of **distinct physical rail sites** reaching a sublinear set of real labels by uniformly bounded powered private paths, not just repeated choices in one support. For example H a fixed positive fraction of the tested rail length permits a bounded number of physical bins; any near-saturated inexpensive list must now exhibit this specific hub escape even with arbitrary strict reversals, distribution, and repeated real endpoints. Our W=0 direct two-rail theorem of course removes the hub escape when applied on the whole two-rail list; the new result handles unrestricted distribution.

## 6. A metric obstruction to the surviving hubs

For any one actual label y∈B and any bin I that is geodesic in the original host metric, the distinct I-sites within distance M of y have span at most 2M along that bin: every two such sites have actual host distance at most 2M by going through y, while their bin coordinate difference is their host distance. Thus at most 2M+1 of the sites of U in I can use any one label y. If every bin is geodesic,
$$
 |U|\le K_b(2M+1)b.
$$
Together with §5 this is incompatible with b=o(m) and bounded K_b. More generally, if b=o(m) and K_b is bounded, at least \(|U|/(K_b b)\) distinct sites of one actual bin lie at host distance at most M from the same real label. Their coordinate span is at least that count minus one. This demands arbitrarily large compression of the original longest rail by bounded host distances. A proof of bounded metric distortion in the relevant portion of the actual dominant receiver would therefore eliminate this escape. One must not silently infer geodesicity of a longest Q or of its restricted bin when the short spoke may travel outside it.

At a completed thin ball, if each record has a tip at depth margin S, its first truncated open path sites are different physical sites in the ball. Combined with the natural linear record count (using actual tip projections for direct chords if necessary), this leads to the assumed bounded mean for list sizes comparable to R. The theorem therefore isolates one concrete remaining high-incidence geometry for the radial program. It does not establish that every thin ball or giant receiver supplies such an almost-saturated list; nor does it eliminate the metric compression itself. The absolute universal series-class ceiling and Erdős #64 still remain open.

The arguments use explicit finite thresholds, exact path comparisons and the separately checked zero-reversal theorem, not a disputed uniform power estimate. [Controls](check_pass848.js) and [receipt](check_pass848.txt) verify extreme witness marking for small repeated-tip relations, and the mark, projection and metric accounting. These are deterministic finite checks of identities, not a graph census.
