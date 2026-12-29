# A fixed exterior pairing for five tripods

29 December 2026 UTC. Written topological and price identities. This upgrades a dense three-bin bank to one passage with independently usable options, even when different bin triples interlace in arbitrary order. Contacts in this note are actual sites. Every listed price refers to one simple path on a private support.

## 1. Three rails

Take three disjoint rail intervals A,B,C. Five records numbered 1 through 5 each have one contact on each rail. Contacts increase in that order after choosing the orientation separately on each rail. Denote the corresponding first and last ends of a rail by minus and plus. The rail intervals may be trimmed to their first and last contacts. Every record offers three real routes between its three pairs of contacts. They avoid all other rail sites, including the unused contact. Distinct records have private interiors off the rails. Pair routes in one record need not be simultaneous or share a center. Write their prices on record i as

    X_i for AB,     Y_i for AC,     Z_i for BC.

The gaps on each rail have arbitrary independent fixed prices. Use the following code words: 0 means skip a record, and 1,2,3 mean select X,Y,Z, respectively. Each word has even numbers of active contacts on each rail. Delete on that rail the intervals between the first and second active contacts, the third and fourth, and so on, keeping the endpoints and adding the selected routes. An uncut end at an active contact needs no extra lead.

For each row of four words, all four systems consist of three disjoint paths with common pairing

    (A-,B-),  (A+,B+),  (C-,C+),

and no extra circuit. With price U(w) equal to total cost inside the three rails and selected paths, the value U(w1)+U(w2)-U(w3)-U(w4) is the indicated expression on the **middle record alone**.

| Distinguished arm | w1 | w2 | w3 | w4 | Difference sum |
| --- | --- | --- | --- | --- | --- |
| A | 13211 | 12131 | 13031 | 12311 | X_3+Y_3-Z_3 |
| B | 13310 | 12131 | 13031 | 12210 | X_3+Z_3-Y_3 |
| C | 13310 | 10221 | 13121 | 10010 | Y_3+Z_3-X_3 |

A direct check is short. The following table gives the deleted-gap bits in increasing order on each rail. For each word the connections in the last column give the ordered list of records used by the three paths, read in the orientations A- to B-, A+ to B+ and C- to C+. An empty list means the direct unbroken rail.

| Word | A | B | C | Three traces |
| --- | --- | --- | --- | --- |
| 10010 | 1110 | 1110 | 0000 | 1 / 4 / - |
| 10221 | 1101 | 1111 | 0010 | 1 / 5 / 34 |
| 12131 | 1011 | 1101 | 0110 | 1 / 5 / 234 |
| 12210 | 1010 | 1110 | 0100 | 1 / 4 / 23 |
| 12311 | 1001 | 1101 | 0100 | 1 / 5 / 243 |
| 13031 | 1111 | 1001 | 0110 | 1 / 5 / 24 |
| 13121 | 1101 | 1011 | 0110 | 1 / 5 / 234 |
| 13211 | 1101 | 1001 | 0100 | 1 / 5 / 243 |
| 13310 | 1110 | 1010 | 0100 | 1 / 4 / 23 |

Comparing the bits row by row in the four-word identities cancels all rail coefficients, even at unequal prices. Off the middle record every pair price occurs equally often with both signs. On the middle record the residual combinations are immediate. For a true tripod the three expressions are twice the actual respective arm lengths. In particular **one unit arm suffices** if the middle record has it. No cost equality is required at the other four records.

## 2. Choosing the orientation adaptively while retaining a single circuit

On a single cycle suppose a family of these modules uses disjoint triples of rail intervals. All their interior supports are private off the original cycle, and no chosen route passes any other cycle site. There is no ordering or noninterlacement restriction between different triples of intervals.

Start with the given cycle. At each module the three as-yet untouched intervals still occur intact in some traversal of the current cycle. In at least two intervals the numbering runs in the same direction relative to this traversal. Name those two A,B, and reverse the traversal if necessary so each runs from minus to plus. The third interval may be oriented either way. Choose the row according to the desired signed relation after this naming.

Keeping the C pair connected through, the operation cuts the two co-oriented intervals and joins their two starts to one another and their two ends to one another. The complementary two stretches run from a plus to the other minus. The new result is one simple cycle. This is true for every word in the chosen row. All untouched intervals continue to occur intact. Their order and orientations up to global reversal depend only on the common pairing, so subsequent choices can be fixed independently of the actual price words used. Induction gives one simultaneous family of genuine simple cycles. For a path between prescribed ends close it by a formal external path with new interior sites, perform the same operations and delete that path. Its edges are never cut or paid as real prices.

## 3. Compression to a true increment

Suppose n disjoint modules all supply the same nonzero signed price d, reversing a row's signs if necessary. Let H bound their four individual totals. As in [the dense-band extraction](dense_vacated_band.md#a-finite-witness-extractor), take successive groups of k modules with 2^k>2kH+1. In each write u_i=U(w1)-U(w3) and v_i=U(w2)-U(w4). Thus u_i+v_i=d. At the first subset-sum collision upon adding an index j, two subsets of earlier indices have sums differing by u_j. Realize this difference using w1 or w3 on the symmetric difference and a common choice elsewhere, and append w2 versus w4 at j. This realizes a difference exactly d, at the same exterior pairing. The groups are independent. Hence one circuit, or the one prescribed-end path, offers a progression of step |d| and span at least |d| floor(n/k). All words in the table use at least two tripod routes per module.

This is an unanchored progression. Its lower price is the total of actual low layouts and unchanged connecting pieces. No claim is made that it already straddles a power.

## 4. Two tips in one interval

There are two additional identities when each record has two contacts a_i,b_i on the first rail in the order a1,b1,a2,b2,a3,b3 and one on the other in the order c1,c2,c3. Encode 1,2,3 by the pairs ab,ac,bc. Use the same deletion convention. In each row the pairing connects starts to starts and ends to ends.

| Arm | w1 | w2 | w3 | w4 | Difference sum |
| --- | --- | --- | --- | --- | --- |
| a of record 3 | 221 | 022 | 220 | 023 | X_3+Y_3-Z_3 |
| b of record 1 | 302 | 122 | 202 | 022 | X_1+Z_1-Y_1 |

Here X,Y,Z refer to ab,ac,bc. Direct tracing verifies the claim. In word order 221,022,220,023,302,122,202 the deletion masks on the first rail are respectively 11001,00110,11000,00111,01100,10110,11100, and on the second rail 10,01,10,01,11,01,11. All words use two cross routes from different records. Any selected ab route simply takes one local interval between its two tips.

These last rows preserve a single current cycle when the two numbering orders agree with one another relative to the current traversal. When they disagree the same pairing splits that cycle. Two such disagreeing modules can be used together if their pairs of intervals interlace on the current cycle. The first split then puts the two intervals of the second on different components and the second exchange reunites them. All fixed-pairing price options remain independent. This handles a restricted two-bin case. No automatic orientation claim for disjoint noninterlacing opposite pairs is made.

## 5. Dense unit stars on one path or cycle

Fix a,b>=0, use L=ceil(log_2(2M)) and assume M tends to infinity. Suppose a simple physical path or cycle has at most O(M L^b) sites. Let m>=M/L^a disjoint unit three-spoke stars have their tips on it, centers outside, in a dyadic-free physical graph. All three feet of one star are distinct, all feet are distinct between stars, and a chosen route visits no other rail site. Then a single simple path with the old endpoints, or a single simple cycle respectively, visits at least M/L^O_(a,b)(1) of the centers. Moreover, under the three-bin hypothesis below the same conclusion comes with that many simultaneous step-two switches.

Put c=a+b+2, take B=ceil(L^(5000c)) and z0=ceil(L^(2000c)). Cut the path linearly, or the cycle at a fixed point, into disjoint consecutive bins of at most B sites. A final short bin is permitted. If at least half the stars have two feet in one bin, select one such star per occupied bin and substitute its two-spoke path for the interval between those contacts. There are at least m/(2B) selected bins. The changed intervals are disjoint, and the center count follows.

**Three-bin hypothesis.** Suppose instead, or separately on a subfamily, at least m/2 stars have one foot in each of three different bins. On that family use the pair-link case of [the uniform saving](SignedTripodSaving.md) three times, once for each pair of roles in the increasing order of their bins. These are separate tests. Each chosen pair costs two and its route is private. In each test discard from consideration all pairs having more than h=floor(B/z0) records, then bound the total on the remaining pairs. Since log_2(2B)<=(B/h)^(.0001) eventually, the number of records with any such thin pair is at most

    O((1+M L^b/B) B z0^(-.001)) = o(m).

Every other triple occupies three pairs on which more than h stars occur, counting the corresponding roles. On each bin there are at most 3B/h=O(z0) different such neighboring bins. Consequently the total number of ordered bin triples remaining is at most O((1+M L^b/B) z0^2)=o(m). Remove triples occupied by fewer than 257 stars. Choose a maximal collection of surviving triples with disjoint bins. Each selection accounts for at most 3B stars by distinctness of the tips. There are Omega(m/B) selected triples.

Within each such triple choose five stars ordered alike on the three rails after possible separate reversals. Indeed order them by the first rail and use the monotone subsequence theorem at 257=(17-1)^2+1 for the second and 17=(5-1)^2+1 for the third. Use Section 2 on the entire family of these triples. The gap prices are fixed and the total cost per word is at most 3B+10. The third record has unit arms in every role, so Section 3 with k=O(log B) gives Omega(m/(B log B)) independent two-unit increments on a **single** fixed-end or closed traversal. The proof never needs the three bins of one module to be consecutive on the original route.

With positive fixed density m>=delta times the order of the path or cycle, one can take z0=floor(B^(2/5)), then fix B sufficiently large depending on delta before the path length grows. The two discarded fractions above are then as small as desired. The resulting traversal visits a positive proportion of the centers. The progression conclusion again requires the indicated supply of three-bin triples.

The same three-bin proof applies to independent price-two pair supports even without actual stars, with the conclusion read as the number of used records. The five-record identities themselves work for arbitrary prices, including unequal spokes. To derive the three-bin hypothesis by thin-pair counting one still needs estimates on **each** pair projection. A signed triple relation alone does not let one apply a power-link theorem to all three of its individual prices.

Run check_five_tripods.py with assertions enabled for the five support and coefficient identities and 9,680 simultaneous assembly tests. Its --table option prints the three-rail traces. These checks concern the local wiring and the common pairing. They are not a census of physical avoiding graphs or a separate proof of the density theorem.
