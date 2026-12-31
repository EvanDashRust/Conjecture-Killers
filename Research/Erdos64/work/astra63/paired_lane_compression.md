# Alternations among paired intervals near a power

31 December 2026 UTC. A written application of [three-lane activation](three_lane_reserve.md), also when the three intervals carry only **two** types of crossing. The argument uses a signed calculation with close contacts, as in [clustered tripods](clustered_tripods.md), and draws on [the price projection](menu_projection.md) and [two-bin tripod projection](CloseTripodProjection.md). The adjustable options below do not require a common pair of consecutive prices. No rank estimate depends on the number of changing endpoint pairs outside a support.

## 1. Records

Take the protected cycle of [three-lane activation §1](three_lane_reserve.md#1-data-and-claim) in order n, with eight reserve prices. All intervals below are in its path part P, away from both endpoints and from the reserve. Let B and q be integers with
\[
                  q\le B^{10^{-7}},\qquad
       \log(2n)=B^{o(1)},\qquad B^6=o(r),\qquad r\le n/B^2,
                                                               \tag{1}
\]
and let B tend to infinity. We allow \(q\ge2\).

A record has two disjoint contact intervals, called its ends. One site represents each end, fixed throughout, and all contacts at that end are within its own interval. All these intervals are disjoint across records. Supports are private off the intervals and the tested paths between tips have no other visits to P. The following records are allowed.

* A unit edge or a crossing of price two at single-site ends.
* Actual crossing prices at two fixed sites, all at most q, of difference gcd one, two or four.
* Three sites of a tripod on two rails, with two tips on one interval and one on the other. The two-tip interval is just their closed span, at most q. Every pair price is at most q and at least one arm has price one or two. One may also specify the three pair routes separately with these prices. They avoid the unused tip. No simultaneous passage through one record is required.

Assume the two ends of every record belong to two different bins of P, each bin of B consecutive sites except possibly a shorter last bin. Write the list of all record ends along P. We prove the following assertion:

> Except for \(O(nB^{-10^{-6}})\) successive pairs, the two ends in the pair lie in the same bin and their opposite ends lie in the same bin, with their representative positions at distance at most \(B^{1/3}\) on each respective side.

In fact the proof controls alternations at all subintervals at once. The input is a specified disjoint list. There is no assertion that every short proper path in an arbitrary physical graph is automatically such a record.

## 2. A two-rail operation

On two intervals of length at most B take five records, ordered alike in separately chosen directions, with successive end intervals separated on each side by more than \(10q\). At a crossing use any indicated pair of tips on the two rails. A cap choice consists of any two records, deleting in each rail the portion between their chosen tips and using the two crossing paths. This changes the pairing in just one specified way: the two initial ends are joined and so are the two final ends. Allow also the following option when record 3 is a tripod. At the cap using records 1 and 2 the cluster span at record 3 is retained straight. We may replace it by the actual pair passage of record 3. The state does not prescribe visits to unused tips elsewhere.

Write S for all these actual savings, integers in \([1,2B]\). Positivity holds since the two drops together exceed \(20q\) against at most \(3q\) possible new charge. These savings are not constant. Indeed at fixed chosen tip pair per record, of price \(p_i\) at i, we have
\[
                          S_{15}-S_{13}-S_{35}=2p_3>0.          \tag{2}
\]
In particular \(\min S\le\max S/2\). Put \(g=\gcd(S-S)\). We have one of the following properties.
* \(g\mid4\).
* Every \(S_{ij}\) and in fact every member of S is congruent to \(-2u\) modulo g for a single \(u\in\{1,2\}\).

For a unit or price-two middle crossing use (2) directly. For the variable case vary the middle price in \(S_{13}\). For a tripod let its two positions on the double-tip side be s then t in the chosen direction, with separation h and arm prices a,b respectively. Let the opposite tip have arm price c. Thus the crossing prices at s and t are \(p=a+c,\ p'=b+c\), and the horizontal pair price is \(a+b\). Changing the later tip choice from s to t in \(S_{13}\) gives \(h+p-p'\); changing the earlier in \(S_{35}\) gives \(-h+p-p'\). In addition the substitution near the cap on 1 and 2 gives \(h-a-b\). Each is a difference between true alternatives of this **one** pairing. Hence \(g\mid2a,2b\). By (2) every member of S is \(-2c\bmod g\). This proves the alternatives regardless of which rail has the two contacts.

## 3. Activation between two destinations

Use three disjoint intervals A,C,D of lengths at most B. Suppose there are seven groups of five records as above, alternately AC then AD then AC and so on. They occur group by group **in that order on A**, and groups of one letter occur in that order on its indicated other rail after each rail is oriented. The ordered hulls of groups on any one rail are disjoint. Consecutive operations in these hulls may have any intervening spaces on the rails. There are no links between C and D required.

The basic cap rule of [three lanes §2](three_lane_reserve.md#2-cap-operations) still applies to these two letters. It only needs the order of the cap groups on each rail they use. For example the unused third lane in a cap does not have to advance during that operation. A nonempty alternating word has the two first ports of its first letter joined, the two last ports of its final letter joined, and the other ports linked, with no internal cycle.

In **any** current connected tour visiting the three intervals intact, some nonempty word of length one or two keeps connectivity. With the three intervals oriented as given, if some two involving A are traversed by the tour in matching directions use that letter alone. Otherwise A has the opposite orientation to both other visits. The two letter operations can then be placed in either order on A. Choose the order making their visits alternate around the tour: reading from the A visit, use the earlier outside rail in the cyclic order at the earlier of the two A subintervals. On the two operations the binary matrix has diagonal zero and off-diagonal ones, so switching both keeps one circuit. Equivalently the first splits and the second joins. The ability to order the two disjoint A portions in either way is enough.

For the one-letter case, use four consecutive groups of letters \(f,g,f,g\) starting with that letter f, and one more f immediately after them. Turn on groups 1,4,5 and choose whether to turn on both of 2,3 as well, in this local numbering. For the two-letter case use four consecutive groups \(f,g,f,g\) in the required order, turning on 1 and 4 with both of 2,3 optional together. Seven alternating groups suffice including a skipped initial group if needed. The active words always begin and end with the two letters needed (the same letter twice for the one-letter case), so they have the required pairing. In particular the original connection decision is unaffected by any choices on 2 and 3. The actual costs there give a menu of additional savings containing
\[
                           \{0\}\cup(S_2+S_3).
\]
Its difference gcd divides both individual difference gcds. If neither divides four, (2) makes the new gcd divide \(2(u_2+u_3)\le8\). Thus in every case it is at most eight, even when not a power of two.

Every such three-interval system can therefore be activated in any tour at a nonconstant list of positive savings, of difference gcd at most eight and maximum at most \(3B\). Supports for distinct such systems are required disjoint, including the three whole intervals. As in [three-lane activation §4](three_lane_reserve.md#4-an-integer-reserve-on-activated-supports), at most \(O(r)\) disjoint systems exist: in the first half of the activation take a common positive difference gcd among at most eight choices, then use the eight-term exterior correction. Earlier alternatives have one fixed pairing, so choices remain independent.


## 4. Uniform alternation and total variation

Remove the records on bin pairs of multiplicity at most \(B^{.95}\). The [menu projection](menu_projection.md#1-a-projection-for-private-link-menus) treats the first two types with \(z=B^{.05}\) there, since no odd prime divides all prices in any indicated menu. For the tripods use [two-bin projection](CloseTripodProjection.md#statement), separating the orientation of occurrence of the close foot pair and keeping the three prices and the span fixed, at most \(O(q^4)\) types. Their signed sum condition follows from the distinguished arm. If the two sides need separate bin classes take a random cut respecting those two roles at a fixed factor. The logarithm bounds follow from (1). When any records exist there are \(O(1+n/B)\) bins, and the case of two nonempty bins in such a partition has \(n\ge B\). Thus the removal costs \(O(nq^4 B^{-.00005})\). Each remaining bin has at most \(B^{.05}\) neighbors among the surviving pairs since the contacts are distinct.

Now take a maximal collection of §3 systems whose **underlying bins** are disjoint. Allow A to be one bin and C,D to be two different other bins, or two disjoint nonempty intervals of the **same** other bin. All systems in this collection are disjoint. Remove every record meeting their underlying bins at cost \(O(rB)\). There can now be no system of §3 on the remaining records, including one using subintervals in one destination bin. Each record has only its two indicated end intervals, and every switch is made without any other contact with any bin.

Fix an A bin. Read the remaining ends there in order. At either of the following tests at most \(O(q)\) disjoint ordered pairs of consecutive ends can go first to the indicated C interval and then to D.

1. C and D are two different other bins.
2. C and D are the two sides of a cut in one other bin. In this case use the list of A ends going to that bin only. Ignore a pair if either opposite end interval straddles the cut.

Indeed both lists of destinations on C and D have all their contacts in disjoint intervals. From a collection of such ordered pairs keep a constant times \(1/q\) fraction for which distinct pairs are spaced by more than \(10q\) at every participating rail. For A it suffices that their two pairs of ends are this far apart. Each retained pair conflicts with only \(O(q)\) others since each of its own four end intervals has length at most q and all intervals on any rail are disjoint. At 35 to the fourth power or more retained pairs, two applications of the monotone subsequence theorem give 35 pairs ordered alike on their C destinations and on their D destinations after orienting these rails separately. From successive lots of five use only their C choices, then only their D choices, and so forth, getting the seven groups required in §3. Each group uses just one A end per pair, so no spacing was needed between the two members of a pair. This contradiction proves the bound.

In the first test consecutive A ends with specified ordered **different** destinations are automatically disjoint as pairs. Hence the number of changes of destination bin along all A lists is at most
\[
                            O((n/B) B^{.10}q).
\]
For each fixed ordered pair of bins take the sequence on A going to its chosen partner, recording the coordinates of their opposite representatives in that bin. For any cut at most \(O(q)\) successive pairs in this list cross the cut, using the second test in each direction and paying at most two more for the single possible tip interval that straddles it. The sum of the absolute differences of successive coordinates equals the sum of these counts over the cuts. Thus it is \(O(q B)\). Over all occupied bin pairs this costs \(O(nq B^{.05})\).

Consequently there are \(O(nq B^{.05-1/3})\) successive contacts in a common bin with partners in another common bin but at separation above \(B^{1/3}\) there. The number of large gaps in the source order is \(O(n/B^{1/3})\) and bin changes in that order cost \(O(1+n/B)\). Reinsert removed records: apart from pairs involving such ends, the claimed adjacency tests concern a pair that was already adjacent in the shortened list. These bounds, the removal counts and (1) give §1.

This variation calculation does not assign any global monotone order to the two associated bins. It only needs the option to choose a different pair of opposite subintervals on a fixed bin in each separate test. [Finite controls](check_paired_lane_compression.py) and [receipt](check_paired_lane_compression.txt) test the cap menus, orientation and degree estimates.
