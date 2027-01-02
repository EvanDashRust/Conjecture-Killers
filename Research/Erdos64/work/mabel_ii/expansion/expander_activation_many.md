# A large interval from a single reserved departure

2 January 2027 UTC. In the [last switch at an exterior landing](activation_band.md#2-a-departure-with-a-reserve) a successful reserve need not spend just two matched ears. If the opposite rail is in use, the backup link frees an entire portion of the first rail. We can install many **disjoint pairs** on the retained opposite piece regardless of its orientation. This also gives rank tests under a denial of large intervals alone.

## 1. Finite replacement

Take the physical conventions and m-edge reference P of [the activation setup](activation_screen.md#1-hypotheses-throughout-the-argument). No denial of a fixed-size activation is assumed here. Use \(d=\eta m/100\), \(0<\eta<1/4\). Let A and B be two disjoint P intervals of at most d edges each. Suppose a permitted simple path \(P'\) at price within \(\eta m/2\) of m contains a subpath from h to b of price at most \(2d\). It proceeds along A from some position a to b on its final portion, and h lies off both rails. Its part before a misses B. There is also a backup h-to-b link of cost at most d otherwise missing \(P'\) and both rails. Use a true chord if available.

Let j active ears with all k choices, each costing at most R, have pairwise distinct tips in the open A portion between a and b and in B. Include whole open variable supports in the privacy requirement. They miss \(P'\), the two rails, one another and the open backup. Every choice remains permitted. On reading the A tips in order the B tips are in either strictly increasing or strictly decreasing order. Assume that the B sites are partitioned into at most f pieces each missing \(P'\) entirely or followed by \(P'\) as one path in either direction. Single sites are allowed. All links in use must belong to the working graph and be legal in the test, including not using any forbidden marker.

For any even positive t with \(t\le\lceil j/f\rceil\) and \(tR\le d\), there is an actual permitted path with kt independent unit changes using exactly those choices on t selected ears. All prices are in \([m-\eta m,m+\eta m]\). This gives a consecutive integer interval of width kt. When the tip orders are arbitrary one can instead use \(t\le\lceil\sqrt{\lceil j/f\rceil}\rceil\), by the monotone subsequence theorem within the chosen piece.

Choose the B piece with most tips, take t of them, and pair consecutively in B order. Their corresponding pairs on A have disjoint closed intervals since the orders agree up to reversal.

* On an unused piece keep the original h-to-b part for now. For each selected pair replace its A interval by one ear, the B interval and the other ear. All replaced portions are disjoint, and all added open portions miss the rest of the path and one another. The dropped cost is at most d and the additions together cost at most \(d+tR\).
* On a used piece first replace **all** of the h-to-b part by the backup. Now all selected A tips and the full intervals between them are free. The B piece remains on the path. Replace each paired B interval by its two ears and the A interval between their other tips. Again this is one simple physical path, regardless of the orientation or placement of the B piece. The dropped cost is at most \(3d\), including the former h-to-b part. The total additions cost at most \(2d+tR\).

The choices on all t active networks coexist, since each pair installs both complete ears, the commanded intervals on a single rail have disjoint sites, and open support privacy includes the unused choices. Thus even the largest change in either direction from \(P'\) is at most \(3d\), proving the claim.

In particular, for \(j=\lceil m^{6\delta}\rceil,\ f=O(m^{2\delta})\) and \(R=m^{o(1)}\) as in [the reserve construction](activation_bins.md#5-the-reserve-on-one-side-of-the-departure), when that setup has actually been achieved we get \(\Omega(m^{4\delta})\) independent changes with monotone tips, or \(\Omega(m^{2\delta})\) without monotonicity. The number of unit changes on each individual ear can be fixed. This is conditional on an actual reserved primary being used. A single direct active offer to a root is different.

## 2. Rank assumptions for a growing test

For the following results assume only that **no** permitted path with kt independent unit changes has every price in \([m-\eta m,m+\eta m]\), with
\[
       t\ge2\text{ even},\qquad R\ge1,\quad tR\le d,\qquad
                                  1\le D\le d/4 .
\]
Use integral R,D for simplicity. An active ear of price through R carries k independent changes on a bounded private network with all indicated prices through R. We only need that its whole open variable support avoids P and that the supports used together are private. In particular we do not assume that a single active adjustment is impossible.

Fix any matching of \(\ell\) active P ears on disjoint intervals A,B of lengths at most d, A first. Their closed supports, with choices, are disjoint. Assume the tip orders are monotone. Thus in increasing order of the A tips \(a_i\) the B tips \(b_i\) are increasing **or** decreasing in P order. Read each rail in the orientation giving increasing indices. Write \(r(x)\) for the number of matched tips strictly preceding x on its own rail in this orientation. A rank is central if it lies in
\[
                 [U,\ell-U],\qquad U=4D+12 .
\]
Set \(Q=t+4D+20\).

An ordinary link is a P ear in the working graph; allow single chords and also P steps for measuring rank. No price changes are required on it. A collection of ordinary links of total length at most \(2D\) meets at most \(2D\) of the matched open supports, by true vertex disjointness. All reserve choices below discard those indices.

The following elementary replacement will be used several times. Suppose a permitted path has been obtained by dropping intervals on A, B and possibly one further short bin C, adding a few links. Suppose a consecutive range of the original matched indices has all its A tips inside one **omitted** open interval and all its B tips in one **retained** part followed consecutively, or the reverse. With t remaining private indices, pair them consecutively and install their two ears per pair on the retained part via the unused one, as in §1. This costs at most \(d+tR\) additions and at most d loss, beyond the preceding path. Orientation of the traversed part is immaterial. Whenever we say to keep t indices here, the omitted region is free of all visits of the path, not merely free of P edges.

## 3. An ordinary link of cost through \(2D\)

If both tips are on one rail the rank difference is at most Q. Otherwise substitute the link itself on P, freeing the skipped rail portion. At least the absolute rank difference less one of the matched tips lie strictly between its two ends. Discard open conflicts and use the preceding replacement on the opposite rail, which is fully retained.

If the two tips lie on opposite rails, the rank difference is at most Q whenever **one** of the ranks is central. For decreasing order we do not need the centrality condition. Write x for the A tip and y for the B tip. Suppose the difference exceeds Q. There are at least the absolute difference less one intermediate matched indices, avoiding equalities with either tip. Use the actual reversal of the ordinary link and one disjoint matched ear with interleaved tips, as follows.

* For decreasing order each intermediate index interleaves the link in P order. Use the first such index missing the link openly. The other intermediate indices after it have tips omitted on one rail and retained on the other.
* For increasing order take instead one index strictly before **both** ranks or strictly after both, missing the link openly. Such a side with at least \(2D+1\) choices exists. Indeed if the central rank is the smaller choose before, otherwise choose after. Both tips of the matched ear are then in the same relative order with respect to x and y in P order, so interleaving holds. Every strictly intermediate index has tips omitted on one rail and retained on the other.

In detail, a reversal drops the two open intervals from x to the selected A tip and y to the selected B tip. In the two increasing index orders, precisely one of these intervals contains the index range in use; the other is disjoint from it. This holds independently of the sign of the original rank difference. Each relevant retained interval remains consecutive on the path. There are at least t still usable indices after the one selected and the \(2D\) possible losses. Apply §2. The losses before it are at most \(2d\) and additions at most \(2D+R\). Thus every resulting choice in both cases is within the band and permitted. This proves the rank bounds.

## 4. Exit to one other bin

Let C be a third P interval of length at most d, disjoint from A and B. Consider all ordinary links of cost through D from **one** chosen rail, say A, at central ranks to C. Then
\[
         \boxed{\text{the origin ranks have diameter at most }2Q,
                     \quad\text{or all arrivals coincide.}}       \tag{1}
\]
We prove first that any two such links from ranks differing by more than Q have a common actual arrival. Their open parts are disjoint since otherwise the two approaches to an open meeting give a same-rail link of cost through \(2D\), contrary to §3. Suppose their two arrivals are distinct.

Denote their tips on A by x,y in that order. Add two different matched ears, denoting their tips by a,b in the increasing A order. In the next table a letter denotes the two endpoints of that link, one on each of its two indicated rails. The table specifies all orders along P.

| Matching order | C position | Order on A | Order on B | Order on C |
|---|---|---|---|---|
| increasing | any | a x y b | a b | x y or y x |
| decreasing | before A or after B | a b x y | b a | x y or y x |
| decreasing | between A and B | x y a b | b a | x y or y x |

The choices exist since each exterior side of the two ranks has at least \(2D+2\) matched indices and the ordinary links spoil at most \(2D\). For every row the matching on the eight tips, together with the retained pairs \((2,3),(4,5),(6,7)\) in P order, makes one path from 1 to 8. For a short check, this is invariant under cyclic shift of the **bins** if one adds the closing pair \((8,1)\) and tests connectivity. For the first row in bin order A,B,C the two words are
\[
                   axybabxy,\qquad axybabyx.
\]
Following the link at position 1 and then alternating retained pairs and links gives respectively
\[
                1,5,4,6,7,2,3,8;\qquad 1,5,4,6,7,3,2,8 .
\]
In order A,C,B the first-row words are \(axybxyab, axybyxab\); the traversals are
\[
                1,7,6,3,2,5,4,8;\qquad 1,7,6,2,3,5,4,8 .
\] In the last two rows the interlacing groups have the reversed matching on the a,b group, giving [the three traversal rows](shared_anchor_matching.md#4-actual-third-destinations). The [finite check](expander_activation_many_check.py) traces all twelve choices directly.

Crucially the strict intermediate matched tips between x,y are retained on exactly one rail. For increasing order the A interval from x through y is retained and the corresponding B positions are inside the dropped a,b interval. In either decreasing case x to y is omitted and the B positions are all on one side of the dropped a,b interval. Thus after discarding open conflicts, §2 supplies kt independent changes. The initial eight-tip path loses at most \(3d\) and adds at most \(2D+2R\), so the whole set fits the band. This contradiction proves the common arrival for any two such distant ranks. If the diameter exceeds \(2Q\) every start is farther than Q from at least one extreme, proving (1). Reversal of P gives the corresponding assertion for B.

This proof allows \(O(t+D)\) exceptional ranks **per direction and bin**. It does not assume any activation-free band at the original fixed value k.

## 5. Rank windows and loss of orientation

Assume the original bisection property at \(T\ge1\) with integral \(D\ge10(T+R+1)\), still \(D\le d/4\). Put \(L=100DQ\) and take any band of ranks \([r-L,r+L]\) all central. Then either rail has its usual P exit options and the following assertions hold about their **union**.

* For a decreasing matching, if there is no ordinary exit of price at most D to P off both rails at any of these ranks, then no ordinary link of price at most D goes from the inner to the outer pieces defined by this band as in [the projection lemma](expander_rank_exits.md#1-the-finite-statement).
* For an increasing matching, every such band has an ordinary exit to P off both rails through D. No other crossing is needed.

Here is the detailed bisection check. Use the A interval from a matched tip of rank \(r-40DQ\) to the matched one of rank \(r+40DQ\). A return avoiding intermediate ranks uses the assumed crossing in the decreasing case, as in [the two-route proof](activation_screen.md#3-project-onto-two-physical-paths). In the increasing case, take the matched ear at the **lower** end over to B, follow P backward from there through the middle of P and back along A to the **higher** end. Its rail visits all have rank at most \(r-40DQ\) or at least \(r+40DQ\). It is a real alternative path.

If there is no indicated exit, every X walk of length at most D from a rail site of rank within \(50DQ\) of r stays within an additional \(DQ\) ranks at all its P visits. Indeed each new leg to a rail costs at most Q ranks by §3, because the preceding rank is central. Neither a first visit outside the rails nor a forbidden step is possible, since the former would be a claimed exit and the latter requires reaching a P terminal first. The geodesic between the two A ends projects within T to their A interval. Consecutive projections therefore move at most \(DQ\) ranks, giving a site with projection within \(DQ\) of r. The same geodesic site is within T of the return. From a return site off P follow the containing matched ear or crossing to a nearer end. The central projection thus reaches an exterior or extreme P site at cost at most \(2T+D/2\le D\), impossible. This proves the assertions.

## 6. What this buys without fixed-k denial

In particular, a polynomial-size reserve as in [the fine-bin argument](activation_bins.md#5-the-reserve-on-one-side-of-the-departure) can be used with fewer changes than the number in §1, even though (1) has \(O(t+D)\) exceptions. For example if \(t=m^\theta\) rounded to an even integer, \(T,R,D=m^{o(1)}\), \(\theta>0\), then \(L=m^{\theta+o(1)}\). Over a run of \(M\gg D Q\) crossed ranks in a decreasing list, or that many central ranks of an increasing one, alternate complete bands give \(\gtrsim M/(DQ)\) exits at rank spacings above Q. In each direction and destination bin, at most one of these exits can have a different arrival from the rest by the distant-rank test in §4. In fact if there are at least two there, all arrivals coincide. Thus on a fixed pair of rails one obtains many repeated exits whenever the available ranks outrun the window size.

If there are many active edges but their actual tip order is arbitrary, choose a vertex-disjoint family first and then a monotone subfamily of at least its square root. Nothing in the stroke counting above requires a single small active change to be impossible. In particular the growing-denial **screen** is available on these monotone subfamilies. A maximal monotone list is not necessarily maximal as a matching; one cannot infer that every remaining active offer meets its support. Nor does the proof turn a direct active offer to a hub into t adjustments. These gaps prevent a general polynomial-width conclusion from this note alone.

[Finite controls](expander_activation_many_check.py) and [receipt](expander_activation_many_check.txt) check the near-price constructions on real paths, including both monotone orders, the disjoint paired substitutions, and the full four-link order table.
