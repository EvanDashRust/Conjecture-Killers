# Short through profiles at two closed contacts

29 December 2026 UTC. Finite computer-assisted input to [the closed-contact search](paid_side_search.md). Use its actual minimum in the two-defect class, with an optional circumference cutoff. Let A be a component off a 2-connected partial graph with exactly two old contacts x and y. Keep A, its contacts and their incidences into A. Do not put any edge xy in the side. The conclusion is for **these contacts** and this minimum.

If the longest simple passage through this side has at most 19 edges, its spectrum contains one entire row of
\[
        [2,2],\ [3,4],\ [4,7],\ [5,8],\ [6,15],\ [7,16].
\]
This is a stronger range than [the earlier test](priced_ear_profiles.md) under the additional incidence hypotheses.

## Extra pruning

By the [two-contact rule](paid_side_search.md#an-exact-two-contact-rule), both terminals have exactly two incidences outside A, hence are already full when a first inside edge is supplied. Each has **at most two** edges into A. Indeed if x had at least three, retain just this side. Its only interior defect is the unique old bivalent in A. The other contact y, if full or bivalent, gives at most one additional defect. If a leaf, prune y. If its neighbor was bivalent, prune that new leaf too. This does not empty the remaining graph, since x had at least three interior neighbors initially. All remaining sites have degree at least two and at most two are bivalent. In all cases the result has smaller order than the original minimum, impossible.

Count the two outside incidences at each pole in all tests against high sites or frozen bivalents. Block a pole from further extension once it has two internal edges. Any site of degree at least three adjacent to a high site or a frozen bivalent cannot gain further edges. Reject adjacent highs or a frozen bivalent with a high neighbor. A branch still needs an incidence at any unfrozen nonpole whose current degree is two, except that a current through menu can already be recorded once there is at most one such degree-two nonpole in all, counting any frozen one. We may stop early on any partial menu containing a previously recorded row.

Start with a longest through path and grow with the [same chord, three-contact and paid branches](priced_ear_profiles.md#exhaustion). For an inner two-contact component neither of its two contacts can be an original pole. Indeed the two contacts have at least two known outside incidences each. Every earlier nonpole has degree at least two, and each original pole has **at least three** outside this new component, counting its two exterior edges and the initial path. Apply the exact two-contact deletion test to the inner component. It contains the unique old bivalent of A. The two contacts must therefore be nonpoles, have current degree two and have no other missing incidence **outside** that component.

In this profile computation only, insert an ordinary path through that bivalent. Keep both of its contacts available for any further allowed edges. The two exterior degrees are fixed but a path alone may not include all the interior incidences. This is different from [the circumference test](paid_side_search.md), where a whole component, including **every** interior incidence, is represented by a price row and both contacts are closed immediately. As before, in the profile search we may relax the location of the unique bivalent by not insisting it is eventually frozen on this path. The flag for the paid branch precludes a second one.

## Computation

[Program](profile_high.cpp) and [receipt](profile_high.txt). Compile as C++20 with support for unsigned 128-bit integers. Run `profile_high 19 9`. The price-mask cross-check through nine constructs each trial ear and computes paths and cycles directly. The recursion and termination checks are as in the [earlier profile program](priced_ear_profiles.md). The first appearance of each surviving minimal profile is listed in the receipt. A computation of minimum representatives of each actual complete spectrum is not claimed.

In the closed-contact search with \(33\le c\le39\), every such side has maximum at most 19. Either of the two large rows, [6,15] and [7,16], is already incompatible with the old graph. Take the outside route with length \(d\ge\lceil c/2\rceil\) by the two links to the longest cycle. Adding the higher endpoint reaches at least 32. If the full sum exceeded c we have an immediate contradiction. Otherwise subtracting nine from that full sum gives at most 30, so the available interval contains 32. This exclusion is specific to the indicated circumference range and the two-contact test. The same code may leave those rows in the trial list and reject them by the old-path masks.
