# A single unfunded R2 turn with arbitrary triangle adjacency

30 December 2026 UTC. This is a finite extension of [the X and R6 angle proof](tt_angles.md) to the R2 type. It covers any number of neighboring T sites and **one arbitrary R2**, and more generally any number of R2 pieces if each component on X and R2 contains at most one R2, as proved in §6. The multiple-R2 test is per circuit and can use supply anywhere on that circuit.

## 1. Setting and result

Use any nonempty assembly of the [six non-P types](triangle_pairs.md#statements), namely T, X, R2, R4, R5 and R6 with \(b\le2\) missing ports. No restriction is placed on the T graph. Use true seams and labels as in [the piece table](six_types.md#1-physical-setting-and-conclusion). We assume the assembly is dyadic-free.

We build a smaller J as below. Call a turn negative only in the specific R2 cases in §3. Let n count these negative turns on a simple dyadic cycle of J and let s count the T, R4 and R5 sites used, counting each of their replacement pieces once. Then
\[
              \text{every such cycle has}\qquad
                            n\ge2,\qquad n>s.                 \tag{1}
\]
In particular if at most one R2 piece occurs, J has no dyadic. This also follows if on each cycle with at least two negative turns one can pay them by different supply visits, even if one cannot choose those payments uniformly over the graph.

Under either sufficient hypothesis we get a strictly smaller simple dyadic-free graph of minimum degree at least two with at most b bivalents. This gives the same exclusions at \(N_3,N,N_2\) according to the missing-port count as in [the six-type theorem](six_types.md). For the full cubic case there need be no bivalent in the output. Higher degrees are allowed.

## 2. The graph J and the choice at an ordinary R2

Use the notation A for the physical augmented menus at X 34,56, R2 34,45 or R6 67. All contain \(2,5,6\). Call X 36,45, R2 24 and R6 24 the D pairs. By the physical sums, doubles of actual seams can have only an A end and a D end. There are no triples. No piece has two doubles. In R2 both kinds use port 4, while the disjoint-path tests in [the angle proof §1](tt_angles.md#1-doubles-and-replacements) use just prices available also at R2 partners. In particular a central X between two D partners uses their augmented price five. Between two A partners it uses their six. A central R6 uses augmented five at the A partner and four at the D partner.

Take the ordinary replacements of that proof. A T is one site, R4 and R5 are triangles with one port per corner, X and R6 are triangles with corner groups
\[
                    1\mid34\mid56,\qquad 2\mid4\mid67 .
\]
An ordinary R2 is a triangle with groups \(2\mid34\mid5\) or \(2\mid3\mid45\). Call the grouped pair the merged pair. Retain single seams and handle each double as follows.

* If D is on X, delete one seam. Its A partner has a merged pair at the double, chosen that way when the partner is R2. In the latter case delete the seam at the R2 port 4. The two omitted ends lie on corners originally receiving two seams each.
* If D is on R6 or R2, call it U and its A partner V. Replace U by a triangle with **distinct** corners for its remaining ports (67 on R6, 35 on R2). Join its third corner to the merged A corner on V by one edge called a link, replacing both seams. At R2 as V use the doubled A pair as the merged pair.

Every piece with a double now has its assignment. The remaining R2 choices will prevent the following obstruction. Look at triangles of **different original pieces** using single seams and consisting of T and two A turns. At any still free R2 merge the A pair used on such a triangle whenever one exists. This is consistent. Otherwise there are two triangles using 34 and 45 respectively. They share the seam at 4. If its partner is T, the two other A neighbors are different by the single-seam assumption. The outer four-cycle on the two A neighbors, T and the R2 uses prices 6,5,2,3 respectively, using 35 on the R2. This gives sixteen. If the partner at 4 is another A piece, it must use two different A turns sharing an incidence, so it is an R2 with contact at 4. The two T sites are different and the outer four-cycle uses 35 on both R2 sites and price three on each T, giving \(5+5+3+3=16\). Thus a choice always exists. Choose freely where no such triangle occurs.

This J is simple by the one-connection rule between pieces. At full occupancy every site has degree at least three. Thus \(b\le2\) holes cost total deficit at most b and J has strictly smaller order.

## 3. Pricing the visits

Take a simple dyadic cycle of J. It is not internal to one replacement, since the only such cycles are triangles. Use one entry per visited piece except for a traversed link, where both of its pieces form one entry. Count logical augmented price q including one outgoing seam per visit, and physical augmented price p with the same convention. Use both visits of a repeated piece together. The deviation is \(p-2q\).

Retain [the angle proof's four kinds](tt_angles.md#2-turn-options-including-simultaneous-visits).

* A rigid entry is a single merged A turn or two such trivial visits on one X. It supplies zero and also **three**. In the double case the latter is obtained by disjoint paths for 34 and 56, of total augmented price seven.
* An ordinary entry supplies zero and at least one of \(+1,-1\).
* An exceptional entry supplies both unit signs and at least one of \(+2,-2\).
* A special entry supplies \(-2,1,2\). This includes 67 on U of type R6 with \(q=2\).

Call either of the last two kinds a miss. The earlier tests use only disjoint actual paths with the same pairing. The new entries are given below. Use the stated kinds even if extra choices exist.

At an ordinary R2, reflect as needed to make 34 its merged pair. At R2 as U when its link is unused, only 35 need be considered. At R2 as V with its link unused, only 25 is possible in the reflected notation.

| Physical turn | p | q and kind |
|---|---|---|
| 34 | 2,5,6 | 1 rigid |
| 23,25 | 3,4,5,6 | 2 or 3 ordinary |
| 45 | 2,5,6 | 2 special or 3 ordinary |
| 24 | 4,5 | 2 ordinary or 3 negative |
| 35 | 3,4,5 | 2 ordinary or 3 negative |
| 34 and 25 simultaneously | 5,6 | 3 ordinary |

A **negative** entry therefore supplies both \(-1,-2\). This is the only additional kind. Every used link gives an ordinary entry. Links with no R2 were checked previously. For a link with an R2 the one passage across U,V has \(q=4,5,6\). With any port choices the following inclusive intervals of p are available, in either orientation of the physical double.

| U | V | p |
|---|---|---|
| R2 | R2 | [6,12] |
| R2 | X | [7,13] |
| R2 | R6 | [7,14] |
| R6 | R2 | [7,14] |

If V is X there can be another passage at its other merged corner. Then the first V visit goes from the link to port 1 using a single edge in the proxy. With U of type R2 the combined q is five or six, and the same physical pairing admits \([7,12]\) in total. There is no such repeated use for a V with fewer than five original ports. No link has a separate physical toll in these calculations.

Two consequences of the precise entries will be useful. Any ordinary entry without either \(+1\) or \(+2\) has q divisible by three. Also every used link offers \(-1\), and every entry on T, R4 or R5 offers \(0,1\). The [finite verifier](check_r2_negative.py) checks the additional prices and these qualifications.

## 4. Cancellation

Maintain the original pairing throughout. All options in different entries are simultaneous. The following elementary rules are convenient.

1. Two misses cancel, using opposite twos when both are special and opposite ones otherwise. Three misses cancel by choosing a signed two and two opposite units, taking minus two at one special if any are present. Thus any number of misses other than one cancels. A single miss can be canceled using an ordinary entry with \(-1\), or in the exceptional case either unit sign there. A single special also cancels against two entries supplying \(+1\).
2. If \(1\le n\le s\), couple every negative with a different supply entry. Each couple can now supply zero and minus one. Therefore even a single miss is paid and a physical dyadic of exactly twice the cycle length results. This holds also when s counts **all** ordinary entries supplying \(0,1\).
3. Suppose \(n=1\) with no assigned payment. If there are misses, take \(+1\) from one when their count is odd, or \(+1\) from each of two when it is even, canceling the other misses. Use \(-1\) or \(-2\) at the negative. If there is no miss, any ordinary with \(+1\) or \(+2\) likewise suffices. In the remaining case every ordinary offers minus one, so if there is also a rigid entry, take its three against minus one and the negative's minus two. With no rigid entry every q is divisible by three, impossible for a dyadic. Thus a surviving case here must consist only of the one negative and rigid entries.
4. For \(n=0\), a surviving case needs exactly one miss. An exceptional miss leaves only rigid entries. A special miss leaves at most one ordinary entry and it cannot offer minus one. In particular no remaining case uses a new link.

## 5. Closing the sparse cases physically

Trace the circular list of original visits after §4, using the retained physical seams. It is a closed trail in a simple graph on the original pieces. Every visit is A with at most one exception. Indeed a special is itself an A turn even at R2. An ordinary double visit contains one A. A repeated piece cannot be a T. If a genuine repetition occurs, cut the list at the possible non-A turn and select two occurrences of one repeated piece at minimum positive separation, excluding the whole list, as in [the sparse closure of the angle proof](tt_angles.md#3-cancellation-and-the-remaining-circuit). The resulting simple circuit has all A turns except possibly its pivot. If there is no repetition use the full list with that possible exception as pivot.

For \(j\ge2\) A turns and one pivot the earlier arithmetic applies also at R2. Each A contains \(2,5,6\), with j-fold sum containing \([2j+6,6j]\). For \(j\ge7\), adding a pivot with minimum l and maximum h fills \([2j+6+l,6j+h]\), since the pivot has gap at most three. Its upper endpoint is at least twice the lower minus two by the displayed menus, so the interval contains a power. For \(2\le j\le6\) the only possible miss is two A turns and a T pivot, and an available price seven at either A gives sixteen.

That last miss would be an unrepeated physical triangle of pieces visiting T, with one special. The R6 special has price seven. At an R2 special the 45 turn, in reflected notation, is **not merged**. The other A must be at X or R2 if no seven is available. No link is in use. A doubled R2 as U cannot use an A here, and an R2 as V has only 25. On a double to D at X the seam at port 4 was deleted at the A end, also excluding the special there. Thus the R2 special must be at a free piece. All three seams of the triangle were single because T has no doubles and the free R2 has none. The choice of §2 then merged the very pair used in this triangle, a contradiction.

This proves (1). If no remaining cycle satisfies its two requirements, J is dyadic-free and the promised comparison follows by pruning a possible leaf as before. The [receipt](check_r2_negative.txt) records the finite computations. No assertion that every assembly with unrestricted R2 multiplicity passes the test is needed here.

## 6. Arbitrary numbers of separated R2 sites

There is a stronger supply count. In particular the comparison always works under the following single condition on the **original piece graph**:
\[
  \boxed{\text{Each component induced by X and R2 contains at most one R2.}} \tag{2}
\]
This allows any seam pattern through T, R4, R5 and R6, and any number of negative candidates. All R2 pieces can for example be separated just by R6 pieces. In verifying (2), include both endpoints of any double in the induced graph when both have the indicated types.

Here are the details. For every entry use its full deviation set with unchanged pairing, except in one case. At a twice-visited undoubled R6 keep the same-pairing sums six and seven and allow the augmented sum eight also. This is available on **each** of the two alternative pairings by the paths in [the R6 calculation](triangle_r6.md#3-two-visits-and-reconnection). When that cost is needed, process the piece at its turn in a sequence of replacements keeping one connected cycle. The current exterior on removing its two transits pairs the four ends, hence permits at least one of the two alternative physical pairings. This reasoning allows multiple changes in the same final cycle. On a used link take its whole same-pairing menu including any further visit to X. No R6 traversal on a used link needs re-pairing. At \(q=4,5\) every used-link menu supplies at least two extra units.

For entries other than negatives let the supply be the nonnegative maximum of the chosen deviation set. Each minimum is at most zero, and the successive differences are at most three, as checked on the physical menus in the verifier. In particular a rigid double at X can give deviations 0 and 3. Every negative offers a full interval ending at \(-1\) of width at least one. Thus with \(n\ge2\) the sum of the negative entries is an integer interval of width at least two. Every subsequent menu translates that interval to another full interval, since its gaps are at most three. It follows that a dyadic circuit must satisfy
\[
                    n>\sum_{\text{other entries}}\text{supply}.       \tag{3}
\]

Trace the original visits, writing a used link as one transition between its two physical piece names. A negative always uses an R2 only once. Between each consecutive pair of negative visits there must be a T, R4, R5 or R6, by (2). Count one unit at each such gap.

* T, R4 and R5 have only one visit and can pay one.
* Each R6 away from a used link can pay one per visit. With two visits use the sum eight at logical cost three if necessary.
* A used link through R6 pays one by the link prices. Its two immediately successive pieces are in one gap, and its only possible further visit is an X visit. No further R6 visit can require this same payment. A used link with no R6 does not serve as a barrier between negatives.

Therefore the supply is at least n, contradicting (3). This proves the comparison under (2).

A further restriction applies when \(n=2\). In that case the sole positive supply must be a T of logical price one, or an R2 using 24 or 35 at logical price two. Indeed every zero-supply entry, including a negative when listed separately, has q divisible by three. Among supply-one entries only those three possibilities have q not divisible by three. Thus the positive entry is unique by (3) and the dyadic total is not divisible by three. In particular with just two R2 sites in the entire graph, any surviving circuit would use exactly one T. This last observation alone does not preclude such a circuit.

## 7. Separating the R2 sites by additional seam cuts

The cut in (2) may be made **after** constructing J. Keep the physical host unchanged. In J delete any further interpiece connections, including links, provided the following budgets hold. Use as the modified piece graph the original pieces with only the remaining connections of J, including a traversable link as an adjacency of its two pieces.

* At \(N\) allow total deficit at most one in the modified J. At \(N_2\) allow at most two.
* In a full assembly of order at most \(N_3\) allow total deficit at most **one** as well. Every replacement uses at most half the number of physical sites of its piece. If the resulting smaller graph has one bivalent, identify that vertex between two disjoint copies. Every cycle remains in one copy, and the order is at most \(2|J|-1<|G|\). If only a strict one-defect comparison is licensed, no doubling is required.

Every surviving dyadic cycle would still have been a dyadic cycle in the original J. Thus (1) and (3) still apply, and §6 uses only the adjacencies of the traced cycle. The charges count loss at an endpoint only after the existing degree excess at its proxy vertex has been spent. A dropped link does not affect the other passages in its two physical pieces.

For example, if there are just two R2 pieces and a bridge of the modified X-and-R2 adjacency graph separates them, it suffices to remove that bridge. In the full case it is enough for at least one end of its connection in J to be quartic, since losing the corresponding incidence there costs no deficit. With the two-defect order license and initially no deficit the degrees of the two ends impose no extra condition.

## 8. Two parity consequences

Suppose first that only two R2 sites occur in the whole assembly. If a dyadic cycle survives, the final restriction in §6 forces exactly one T. Both R2 entries are negative, hence neither is used on a link. Each other visit must have zero supply. This requires an X with a logical sum three, either a single 35 or 46 or a double with one merged turn and one other turn. No used link, R4, R5 or R6 has zero supply under these conditions. Thus
\[
                              k=7+3m
\]
with m different X sites. Necessarily \(k\ge16\), so \(m\ge3\). Removing the T from this circular list leaves one walk inside the X-and-R2 component of the two negative sites. It therefore suffices that this component have at most two X sites.

There is an extension allowing unboundedly many R2. Use just T, R2, R4 and R5. Suppose that at most **one unordered pair** of R2 pieces are adjacent in the piece graph. Then J is dyadic-free.

Indeed if a dyadic cycle survives it has \(n\ge2\) negative entries. Every gap between successive negatives must contain a T, R4 or R5 except possibly a direct passage between the two adjacent R2 sites. There is at most one such exceptional gap even at \(n=2\), since J has at most one connection between the pair. More explicitly any gap using only R2 sites must be this single adjacency, because its two distinct end sites lie in a component of order at most two, and an edge cannot be repeated. By (3) this gap is used, so both R2 sites there are negative. Their connection is an actual retained seam, since a traversed link would combine both ends into an ordinary entry. Every other gap now has exactly one supplier contributing just one, and no other R2 can occur in a gap. Such a further R2 would need either another adjacency to an R2 or two supplier occurrences. Here each supplier has just one visit. No used link remains possible.

Consequently there are n negative entries of logical price three and \(n-1\) suppliers of odd logical price. At T this price is one and at R4 or R5 it must be three, because a price-two turn there has supply three. The sum is odd, the final contradiction.

### Scope of the two-negative test

Two isolated negative entries and one T cannot always be repaired by their numerical menus together with zero-supply entries. Two 24 entries of logical price three on R2, three 35 entries of logical price three on X and one T give logical total 16. Physical prices range from 19 to 31. This is realized locally by a circular list of these pieces joined only at the indicated turns. Each such piece is itself dyadic-free. The control has missing incidences in excess of the hypothesis. Its role is to exhibit the arithmetic limit, not to negate the comparison for a full assembly.
