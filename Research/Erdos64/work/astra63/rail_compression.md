# Compressing the rail visits of an arbitrary protected traversal

31 December 2026 UTC. A finite routing lemma for [permutation rungs](permutation_rungs.md). The same traversal gets short on **both** sets of intervals. The exterior is kept completely, while its order and direction on the new route may change. The bound does not use a graph minimum or forbidden lengths.

## 1. Data and claim

Take k disjoint P intervals, with \(k\ge1\), and l disjoint Q intervals, disjoint also from P. Their union carries n rungs, each from a P to a Q interval. All contacts are different and the open rungs are private and miss the intervals. Join the P intervals in some order, with either direction for each, into **one** circle by prescribed exterior links between their ends. These links are disjoint off their incident ends and miss all other sites used here. This includes one formal closing edge if desired. We work in the resulting graph only.

Compress the intervals to their ordered rung contacts. Give each P interval an extra terminal on each side of that list, so that the exterior links can always be handled separately, even at an empty or singleton interval. The Q intervals may be trimmed to their contacts. Unused end stubs and the extra P terminals have no branching, so a traversal lifts to the original intervals, suppressing the auxiliary steps. Count every interval edge at cost one and every rung and exterior link at zero. This auxiliary cost never prices a physical cycle.

Let r be the greatest number of rungs in a simple circuit using **every** prescribed link. Let W minimize the interval cost on those circuits. The reference P circle is available. If k is one and the link is the closing edge, then r is the ordinary maximum between the P ends. For every positive integer D,
\[
  \#\{\text{rung contacts on W}\}
      =O\big(n/D+D r+D k^3+k+l\big).                           \tag{1}
\]
In particular, if \(r=o(n)\), \(k=o(n^{1/3})\) and \(l=o(n)\), there exists a circuit retaining the entire prescribed exterior with just \(o(n)\) contacts on all the local intervals combined. The D in (1) may then tend to infinity slowly. The constants are absolute. All modifications below give a single circuit when compared to the minimum. No comparison asks to preserve the earlier rung choices.

## 2. Paying close pairs and double visits

First mark a rung if it has another contact pair within D steps on **both** original intervals, meaning the two rungs have their P ends on the same P interval within D steps and their Q ends on the same Q interval within D steps. At most \(O(Dr)\) rungs are marked. Indeed select a maximal disjoint family of witnessing pairs, with disjoint closed P hulls and disjoint closed Q hulls. They all give simultaneous detours on the reference P circle, so their number is at most \(r/2\). Every marked rung is within \(2D\) on at least one interval of one of the selected representatives, by maximality.

The at most r rungs used on W account for at most \(2r\) contacts. Removing the prescribed links breaks W into k ordered passages, and removing its used rungs too breaks it into at most \(k+r\) rail segments. Each segment runs along a single original interval in one direction. A contact on W of an unused rung has both adjacent W edges on its rail. In particular a nontrivial passage between two such different contacts in the same local passage costs at least one.

Consider the unused rungs whose **two** contacts lie on W. These are direct chords of zero cost in the auxiliary metric. No such chord can have both ends in the same passage, by shortcutting. Between any two given passages the ends of the chords occur in reverse order around W. Otherwise the two chords with alternating contacts \(1,2,3,4\) in that order could be installed instead of the two costly sections from 1 to 2 and from 3 to 4. This leaves one circuit retaining the exterior links.

Delete from this chord list the first and last chord per pair of passages, using their orders on either passage. This deletes at most \(2\binom{k}{2}\). We claim all remaining chords are noncrossing around W. For a prohibited alternation from two different pairs of passages we will use four old chords with ends ordered as
\[
                         16,\ 25,\ 38,\ 47                      \tag{2}
\]
on eight cyclically ordered contacts. Each of the sections \(12,34,56,78\) lies in a single passage. Replacing those sections by (2) gives just one circuit. Starting at 1 it visits \(6,7,4,5,2,3,8\) and returns to 1, with the retained portions traversed in the indicated directions. The removed cost is positive and the inserted cost zero.

If the alternating chords use four different passages, choose two chords at each of the two pairs, which exist from the deletion rule. The reverse orders just proved give (2). If they share one passage A, call the other two B,C in cyclic order after A. A crossing means that on A the B contact occurs before the C contact. The first/last deletion guarantees another B contact earlier and another C contact later. Thus we have \(B,B,C,C\) on A and the required reverse orders on B and C. Again (2) applies. This proves the claim using only the original chords once in each comparison.

Now group the surviving chords by the two rail segments they join. Contracting each segment to one point of the circle gives a simple outerplanar graph after ignoring multiplicity. Hence there are at most \(2(k+r)\) nonempty groups (the ordinary polygon triangulation bound, including the cases of one or two sites). On either incident segment all contacts of one group are consecutive among retained contacts. Indeed a contact between two in that group has to go to the same opposite segment, since it cannot go to its own segment and any further segment forces a crossing of one of the two bounding chords. The reverse order within each group gives a collection of disjoint pairs on both segments by pairing consecutive contacts, losing at most one chord per group.

These pairs still have disjoint closed hulls on **all the original intervals**, since the W segments themselves are disjoint and the lists of groups do not mix there. Replace the P portion of every such pair on the original P circle by its two rungs and its Q segment. This is one simple circuit retaining every prescribed link, so at most r chords were paired. Including the deletions, the number of double-visit chords is \(O(k^2+r)\).

## 3. Paying single visits with free intervals

At most \(2k+l+r\) contiguous segments of the original rail intervals remain off W: there are \(k+l\) original intervals and at most \(k+r\) visited segments. Split the off-W portions into bins of at most D consecutive contacts, using at most \(2n/D+2k+l+r\) bins. A rung with just one contact on W gives one incidence between a passage of W and a bin. These are the only rungs still to count.

If two such incidences land in the same bin and same passage, the W cost between their on-path ends is at most D. Otherwise use the free route through their two rungs and their bin, a shortcut of cost at most D. When the intervening part of W stays on a single rail segment the rungs are marked in §2. When it uses a rung of W, each contact is within D rail steps of a used rung on its own rail segment, since it can go to the first such rung in the indicated direction. Thus the entire set of incidences repeating a passage at a bin costs \(O(Dr)\), by the close-pair count and the at most \(2r\) used rung tips. Remove all of them.

A remaining bin now sees distinct passages. Those seeing at most two cost \(O(n/D+k+l+r)\) incidences altogether. For every given triple of different passages, only \(O(D)\) bins can see the whole triple. To verify this, take one such bin. Each passage contact there has at most \(4D+1\) contacts of other unused rungs within W cost \(2D\) along that passage, since unused contacts are separated by positive integer cost. Thus if more than \(3(4D+1)+1\) bins see the triple, there are two bins whose three contacts on the same respective passages have distances in W cost all greater than \(2D\). In at least two of the three passages the bins occur in the same relative order around W. Use just those two passages. Link their first contacts through one bin, their second contacts through the other. The links are private, as the two off-W bins are disjoint and the four rungs have distinct contacts. An alternating two-link reversal on W replaces the two expensive sections by links of total cost at most \(2D\), keeping all exterior links in a single circuit. This contradicts minimality.

A bin seeing s distinct passages, \(s\ge3\), can charge all its incidences to at most \(3\binom s3\) units. Summing over triples therefore charges \(O(Dk^3)\) more incidences. This proves (1).

## 4. Quantitative use and limitation

The optimized bound for the local visits is
\[
                      O(\sqrt{n(r+k^3)}+l+k)
\]
when \(r+k^3\le n\), by taking the nearest larger integer to \(\sqrt{n/(r+k^3)}\). The argument also applies to **weighted lengths of the physical rungs only as an unweighted selection**: the cost used to shorten is always on the compressed order, independent of the physical weights. It retains the global path outside the intervals as a set of sections with possible direction changes. It does not prescribe the order of those sections.

A local short traversal is useful only if enough of the released contacts can be revisited on a new long traversal. In a graph made of many separate local systems, replacing each one's P intervals independently with an arbitrary such minimum could create detached circuits. Instead process one at a time and close the current exterior of that system to a matching. Any untouched intervals of other systems remain whole on the current circuit. Earlier used rungs are protected when they lie outside the next system. This works in particular for independent subsets with mutually disjoint closed P and Q intervals, changing the current P directions and order before each new test. It does not allow an arbitrary exterior matching if the original P continuations do not already give one circuit.

The [finite tests](check_rail_compression.py) and [receipt](check_rail_compression.txt) check actual minimum-cost systems, the two reassemblies, the noncrossing deletion and the bin rule. No asymptotic linear rung conclusion is claimed here.
