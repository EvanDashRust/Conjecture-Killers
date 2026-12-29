# Arbitrarily many power scales yield disjoint ordered ladders

29 December 2026 UTC. Written theorem using the [power-link estimate](SignedTripodSaving.md), [sharp even selection](sharp_even_word.md) and [binary switch calculation](turn_switches.md). There is **no** near-power or order-minimum hypothesis. In particular the argument does not require charge control on switches of bounded size, the weak interval predicate or any first-failure restriction.

## Statement

Take a simple cycle C in a finite simple dyadic-free graph of circumference c. Take a matching of proper ears on C with actual prices powers of two at least K. The ears can be arbitrarily long, at different prices. Their open interiors miss C and one another, all tips are different, and no cycle edge is an ear. Write \(f\) for the involution taking every tip to its partner.

For some absolute \(\eta>0\), at most
\[
                                  O(cK^{-\eta})                  \tag{1}
\]
consecutive pairs of tips in the cyclic order have partners **not** consecutive in that order. One can include in this count every consecutive pair whose intervening C gap, or the corresponding gap between its partners when consecutive, exceeds \(K^\eta\) edges.

Consequently there is a family of \(O(cK^{-\eta})\) ordered ladders with **all** their rail intervals mutually disjoint on C, using all but \(O(cK^{-\eta})\) ears as rungs. On the two rails in a ladder, the lists of matching tips correspond exactly in order up to reversal and consecutive gaps are at most \(K^\eta\) edges. Every matching tip in either closed rail interval belongs to this ladder. One may arrange that both rails have at least two rungs and strictly fewer than half the C sites each. Either orientation relative to C is allowed. If desired, the [unrestricted link cut](sharp_even_word.md#a-linear-cut-without-a-logarithm) now costs \(O(cK^{-\eta})\) sites on any specified spaced source list for this whole family, for links avoiding the interiors of these rungs.

For example if the matching leaves \(o(c)\) sites uncovered and \(K\to\infty\), the rungs partition, up to \(o(c)\) losses, into ordered ladders on **uninterrupted unit-spaced** C-intervals, with \(o(c)\) ladders. Just split wherever a gap is not a single edge.

One may take \(\eta=1/100000\). It suffices to argue for K sufficiently large. Count a class D for each power \(D\ge K\), separately at first. No logarithm in c can be spent on an error from the lower end K. The following estimates use that at most \(A=c/D\) rungs of this class occur on any simple cycle. We always use the full prescribed passage of an ear in counting it.

## Cutting at nonmonotone triples

Put \(\rho=2/100000\). First omit the class D rungs of cyclic tip separation at most \(D^{1-\rho}\). There are \(O(cD^{-\rho})\) of them. Indeed greedily choose disjoint closed short arcs between paired tips. Each accounts for at most \(O(D^{1-\rho})\) original rungs by tip distinctness. Insert all selected rungs in place of the short arcs, on a single simple cycle. Take C cuts into disjoint path bins of at most \(\lfloor D^{1-\rho}\rfloor\) sites each, numbering \(O(c D^{-1+\rho})\). All remaining rungs go between different bins.

For each triple of these rungs between the same two bins whose orders are neither matching nor reverse, mark the two closed intervals spanned in the bins by its tips. A family with all these intervals disjoint has size at most \(A/2\). The two rail gaps of a chosen pair of rungs can be removed and replaced by the rungs, retaining one cycle, whenever their tips alternate in the current tour. When reaching a fresh triple both intervals are still intact, and whatever their current directions some two rungs alternate. This adds two rungs permanently per triple.

Consequently \(O(A)\) sites on C hit all the marked double intervals. For completeness take a fractional packing of total weight W and sample each double interval independently with probability its weight divided by eight. Two intersecting objects have at least one of the four ends of one in the other. The expected number of unordered conflicting pairs is therefore at most \(4W/64\) since the total fractional mass at any site is at most one. Deleting one object per conflict gives a disjoint family of size at least \(W/16\). By finite linear programming duality a fractional transversal of weight at most \(8A\) exists. In each double interval one of the two intervals has transversal weight at least a half. On each bin hit all these latter intervals greedily at first right endpoints. The intervals generating the points are disjoint, giving the claimed bound.

Cut away these sites and split the bins at them, omitting all class D matching edges incident to removed sites. In the remaining \(t=O(cD^{-1+\rho})\) pieces the matching is monotone between each pair of pieces. Indeed any list of different values which is neither increasing nor decreasing has a nonmonotone triple.

## A dense pair and consecutive images in it

For this D use [the power-bin theorem](SignedTripodSaving.md#statement) with capacity \(B=D\) and multiplicity \(h=\lfloor D^{.9}\rfloor\), applied to precisely those pairs of pieces having at most h rungs. Its logarithm condition holds for sufficiently large D. Their total number of rungs is
\[
                       O(tD\,(D/h)^{-.001})=O(cD^{-.00008}).
\]
Omit these too. Call the remaining class D matching L. Work for now in the **cyclic order of just L tips**. In each neighboring pair of pieces carrying L label the consecutive edges of their monotone matching in the order on one piece. The labels on the other are in order or reverse.

Except for \(O(cD^{-.1})\) L tips, each has predecessor and successor in its own piece-pair list, and both those neighbors have offsets at most \(D^{.2}\) from it on **both** pieces. Indeed a piece is incident with at most \(D^{.1}\) neighbors by its length and the multiplicity threshold. The total length of all gaps in all lists, counting both sides, is at most \(cD^{.1}\). The first and last items in all lists cost \(O(cD^{-.9})\).

Consider consecutive L tips x,x' with intervening C length at most \(D^{.2}\), both in one piece and both passing this predecessor and successor test. All but \(O(cD^{-.1})\) consecutive pairs qualify by summing C gaps and counting cuts. Write \(y=f(x),\ y'=f(x')\).

**Claim.** Only \(O(cD^{-.2})\) qualifying pairs have \(d_C(y,y')>D^{.4}\).

For a contrary pair, take the predecessor at x on its own list, in forward C order on the source piece, and take the successor at x' on its list. For either tip and its auxiliary mate in the list use the two closed intervals on C between the two source tips and between the two target tips. They are the two windows of a four-port switch, changing the two old arcs to the two actual rungs. The four windows are disjoint. Indeed the source windows end at x and start at x' respectively, the target windows are far apart, and all rungs still span more than \(D^{1-\rho}\) along C. Greedily keep a family of s systems with disjoint windows, losing at most a factor \(O(D^{.2})\) from the original count. Each of the four windows has a tip x, x', y or y' at one end, each such tip has at most two roles of each kind in the proposed systems, and lengths are at most \(D^{.2}\).

Turn all \(n=2s\) switches and count the resulting k circuits. By the [connected-count formula](turn_switches.md#the-two-extrema), \(n+1-k\le A/2\), since that many switches can be made while obtaining just one simple cycle, and each uses two designated rungs. There are \(2n\) connectors, the C portions between successive windows. A circuit using only one connector would require that connector to have length at least \(D^{1-\rho}\), because it closes along one rung. Thus the number \(k_1\) of such circuits is \(O(cD^{-1+\rho})\). The number of connectors off the two-connector circuits is at most
\[
                         k_1+3(2n-2k+k_1)
                           = O(cD^{-1+\rho}).
\]
This follows by counting connector surplus above two on circuits of size at least three. The gap from x to x' in each system is indeed a connector since no L tip occurs strictly inside it and every window ends at L tips. If on a two-connector circuit it therefore has a mate connector between the target tips y and y', of length above \(D^{.4}\). Distinct systems require distinct such connectors. Hence \(s=O(cD^{-.4})\), proving the claim.

For consecutive qualifying tips with target distance at most \(D^{.4}\) the targets are in one common piece except at most \(O(tD^{.4})\) times, by charging tips near piece boundaries. They then come from one common list. We conclude that all but \(O(cD^{-.1})\) consecutive L-tip pairs are in one common piece-pair list and are consecutive in that list, with both offsets at most \(D^{.2}\).

## A precise gap restriction for other links

Split each such list wherever its two consecutive members are not consecutive L tips on **either one** of the rails, or their gap exceeds \(D^{.2}\) on either rail. The number of runs obtained is \(O(cD^{-.1})\). To check the accounting, a gap interrupted by another list in the L order can be charged at the first interruption to a consecutive pair not on a common list. Sum on both sides. Long gaps are counted directly by the total length bound. Each run now occupies two closed disjoint intervals on C and **all** these intervals are disjoint, since in either one the L tips are exactly those of the run. Index the rungs 1 through the run size and interpolate coordinates along both rails. Drop runs shorter than 50 at a total cost \(O(cD^{-.1})\).

A rank gap is the open rail part strictly between successive rungs, with the corresponding gap on the other rail given the same index. Test as links every ear of the **original** matching outside the designated rungs, irrespective of its length and including all other price scales. For all but \(O(cD^{-.1})\) rank gaps the following hold for **every** link touching them.

1. Its other end is on this same ladder at coordinate distance less than five.
2. If on the opposite rail it is in the **corresponding gap**.

For the first assertion omit the first and last 12 gaps per ladder, take one failure per remaining failing gap and thin to separation six in coordinate, at constant loss. A link witnessed twice is counted just once by retaining one of its witnesses. Apply [the ordered-link bound](sharp_even_word.md#an-ordered-ladder-application) to these ladders with rung count bound A and arbitrary actual link lengths. For the second assertion it remains to consider links between different gaps within five positions on opposite rails. Neither end can be a rung tip. At least one rung lies strictly between the contacts in coordinate. With a fixed margin of ten indices about the tested gap one can route two through tracks in this portion by switching one track via the link and the other via one such intermediate rung. A different pairing uses left and right caps by separate rungs. For a set of these tests spaced by at least 24 ranks the supports are disjoint. In each portion at least one of the two alternatives keeps one circuit, whatever the current order of the portions. Thus at most A spaced tests exist. This proves both assertions.

Call a class D tip regular if its rung survives in the long runs and both its ends are interior, with the two adjacent rank gaps on **each** rail satisfying the assertions. Otherwise mark the whole rung exceptional. There are
\[
                               O(cD^{-\rho})
\]
exceptional tips, counting all previous discards. Every regular tip thus has the stated ladder evidence in its own class. Keeping this evidence entails no disjointness assumptions across classes. The tests for each D were on their own cycles.

## Interactions of widely different powers

Put \(R=K^\eta\). Consider consecutive tips \(x,x'\) in the **full matching**, in forward order at a C gap at most R, with both regular. Denote the powers at x and x' by D and E respectively and their partners by y and y'. In particular
\[
            d_C(x,y)>D^{1-\rho},\qquad d_C(x',y')>E^{1-\rho}.
\]
In the D ladder at x, our x' is either the very next D rung site, or in the open gap after x, by full matching adjacency and interior regularity. Thus y' is either at distance at most \(8D^{.2}\) from x on the same rail, or is at the next site or inside the counterpart gap after y in the matching orientation, at distance at most \(D^{.2}\) from y. Here and below the matching orientation is the local order of that ladder, possibly reversed from C on the opposite rail. Apply the same observation with E at x', considering x before it.

The same-rail case at x forces
\[
                              E^{1-\rho}\le R+8D^{.2}.
\]
Consequently \(E^{.2}=o(D^{.2})\) uniformly in that case. But applying the observation at x' places y within \(8E^{.2}\) of x' or y', both impossible by the D span. The reverse same-rail case is excluded identically. Therefore y' lies at the next rung or in the indicated counterpart gap from y, and y satisfies the reverse rule from y'. In particular
\[
                        d_C(y,y')\le \min(D^{.2},E^{.2}).
\]
The short arc from y to y' is contained in both indicated closed gaps. It is unambiguous since \(D,E\le c\) and K is large.

Suppose there is an intervening tip z on that arc, taking the first from y. We may assume z is regular and the gap from y to z is at most R. Failures of these conditions cost \(O(c K^{-\rho}+c/R)\) in total over all tests, by the injectivity of the partner map, at most two directions at y, summation of the geometric errors over powers, and the total C length. Apply the just proved pair result to y,z. Then \(f(z)\) lies in the D gap immediately after x, since z is strictly in its counterpart at y. It cannot be a D rung of this ladder since z is strictly inside that gap.

Now z lies also strictly in the E gap at y'. Apply assertions 1 and 2 there. The end \(f(z)\) cannot be within \(8E^{.2}\) of y' on that same rail. Indeed
\[
           d_C(x,y')\ \ge\
              \max(D^{1-\rho}-D^{.2},\ E^{1-\rho}-R),
\]
while \(f(z)\) is within \(D^{.2}\) of x. Thus \(f(z)\) must be in the E gap immediately **before** x'. The two indicated source gaps, after x and before x', can intersect only strictly between x and x': both are of length at most \(c^{.2}\), with directions fixed by the original short arc x to x'. This contradicts full matching adjacency. This argument also applies when D equals E.

Thus (1) holds after charging all exceptional endpoints and all gaps exceeding R, including such gaps between consecutive images, the latter again by injectivity. Empty or bounded size matchings present no problem since if a rung exists then \(c\ge K\).

## From cyclic adjacency to disjoint ladders

Keep a C adjacency between consecutive matching tips only when both are regular, the gap has length at most R and their partners also have such an adjacency. The retained graph of adjacencies is invariant under f. Every path component is mapped onto another path component in order or in reverse. A component cannot map to itself: a fixed tip is impossible, and swapping two adjacent tips would violate the large separation of a regular rung. If the full cycle remains then f is a fixed-point-free involution on a cycle without adjacent swaps, necessarily the shift by half its order. Cut at an opposite pair of edges in that case. Delete isolated tips in pairs. Trim each path to the closed arc traversing exactly its short retained gaps. The intervals are disjoint and paired as claimed. If a rail is too long, split both partners at corresponding gaps. At most a bounded number of extra cuts makes every rail shorter than half of C, since gaps are at most R and all rail intervals were disjoint already. An isolated rung may be discarded for each extra cut. This proves the ladder statement.

The appearance of long ordered rungs alone is no contradiction. A planar ladder closed by caps can confine every simple cycle to at most two rungs. These arguments do not infer openness of a cut label or variation from a transverse rung while both rails are occupied.

The [finite controls](check_heavy_power_ladders.py) and [receipt](check_heavy_power_ladders.txt) test the paired order, two-connector counting and mixed-scale adjacency geometry separately. They do not verify the external projection input or an asymptotic threshold.
