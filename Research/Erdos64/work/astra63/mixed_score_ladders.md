# Disjoint ladders of costly paths on a rim chosen with clipped prices

30 December 2026 UTC. Written application of [clipped path bills](clipped_routes.md), [two-scale order arguments](heavy_power_ladders.md), [long windows](long_ear_windows.md) and [the ordered-link argument](sharp_even_word.md). No individual raw interval test. This note concerns a single opening, with every cost inside one logical edge coming from its actual private slot.

## 1. Mixed score and statement

Consider proper rigid openings, or rigid openings with one of the terminal qualifications of [clipped routes](clipped_routes.md#1-scope), in ordinary derivations strictly below N. Suppose one opening has a simple logical circuit of length at least \(cM\), with fixed \(c>0\), M the largest logical circumference over the derivation. Write \(p_e\) for each edge's true maximum. Every path and circuit in the opening has total maximum bill at most \(C_0M\) after dropping J edges, with absolute constants allowing the fixed enclosure constant. If \(M\to\infty\) we may assume \(M\) sufficiently large throughout.

Put \(T=\lceil M^{.95}\rceil\), choose a fixed positive integer \(b>4(C_0+J+1)/c\), and use
\[
                            w_e=b+\min(p_e,T)
\]
as an auxiliary score. Let C be any simple logical circuit of **maximum summed score**, with m logical vertices. Then
\[
                m\ge cM/2,\qquad w(C)=O_c(M).
\]
The lower bound follows since the available score is at least \(bcM\) and the terms besides b each contribute at most \(C_0M+JT\) altogether. Every simple logical path or circuit has score \(O_c(M)\). Every C-ear, meaning a simple logical path between two distinct C sites, with no internal C site or C edge, has score at most each cyclic score distance along C between its tips. Otherwise replacing the corresponding arc increases the score. Chords are permitted. **No score is used as a physical cycle length.**

Take any matching of C-ears, disjoint including the tips, of score at least H each and with a nonbare slot on each. For \(H\ge2\), except for
\[
                          O_c(M H^{-1/100})                     \tag{1}
\]
ears, this matching splits into the same order of magnitude of ordered ladders. All the rail intervals of all the ladders are disjoint. Successive rungs have corresponding tips in the same order up to reversal, with successive score gaps at most \(H^{1/100}\) on **both** rails. A rung is one of the actual original ears, with all its vertices and whole original slots. In the interior of a rail interval every original matching tip is a tip of the ladder there. Constants in the exponents are chosen for convenience.

## 2. The one-scale input

We can assume H is large and \(H=O_c(M)\), since higher prices in score are impossible. By [the expensive-slot cut](clipped_routes.md#4-global-physical-consequences) all but \(O_c((1+M/T)^2)\) ears in the matching avoid edges with \(p_e>T\). Indeed a surviving ear in the return core of the surviving sites of C would contain such an edge. One may use C minus an edge as the one starting path. Set the affected ears aside but keep them as possible links for all later tests. This cost fits (1).

Take a dyadic class \(D\le w(U)<2D\) of remaining rungs U, so \(D\ge H/2\). Every actual simple logical circuit uses at most \(A=O_c(M/D)\) of these rungs in full. Use disjoint consecutive vertex bins on C of score diameter at most \(D/128\), splitting at every rim step with \(p_e>T\). The number of bins is
\[
              O_c(1+M/D+M/T)=O_c(MD^{-.95}),
\]
by the path bound and greedy subdivision. A rung connects distinct bins. Every bin can be realized on a physical path of length at most D.

On bin pairs of multiplicity at most three choose one representative. Each has a unit change at physical prices at most \(2D\), since its slot maxima sum to at most its score. The [adjustable projection](adjustable_projection.md) on the resulting simple graph charges at most
\[
        O_c\!\left(MD^{-.95+7/9}\log^{14/3}(2D)\right)
                                =O_c(M D^{-.15})                \tag{2}
\]
original rungs to these pairs.

For the pairs of multiplicity at least four the [heavy-pair order and trimming](long_ear_windows.md#making-the-repeated-pairs-disjoint) hold with the present score. Recall the argument. Two contacts in the same two bins occur in reverse orders around C, or the two resulting interlacing ears could replace two short gaps for a longer circuit. Two heavy pairs on four bins cannot alternate in the cyclic order of bins. Two rungs per pair would appear in order \(16,25,38,47\) on eight tips. Dropping gaps \(12,34,56,78\) and using these rungs gives one circuit and gains score. Hence the heavy graph on bins has only linearly many edges in its order, by noncrossing.

Discard first and last contacts on both sides of each heavy pair. If I is a common bin for two partners J,K in that cyclic order after I, every remaining K contact in I must be before every remaining J contact. Otherwise take two original J contacts before two original K contacts in I using the discarded extremes. This is again \(16,25,38,47\), now with two of the dropped gaps in I. The retained hulls are therefore disjoint. All comparisons used here improve a **single** circuit since each dropped gap costs at most \(D/128\) and each inserted path at least D.

Split both lists at every successive score gap larger than \(D^{.2}\) on either side. The number of runs is \(O_c(M/D^{.2})\) by disjoint hulls. Discard lists shorter than fifty. This gives ordered class ladders with all rails disjoint within the class, losing \(O_c(M D^{-.15})\) rungs in total, with the end losses included.

## 3. Mixed order

Apply [the gap restrictions and subsequent argument](heavy_power_ladders.md#a-precise-gap-restriction-for-other-links) to these one-scale lists. Here are the data checks and details of the change of metric.

Use as links all the other original ears of every price, including earlier discards, apart from the designated rungs in this class. They are private including their tips, missing all designated interiors. Rank coordinates count rungs as before. Within each gap use any strictly increasing interpolation along the rail. Outside \(O_c(M D^{-.2})\) gaps, each link at an open gap stays in that ladder within five coordinates, and an opposite-rail destination lies in the corresponding open gap. Indeed the [ordered-link bound](sharp_even_word.md#an-ordered-ladder-application) gives \(O(A+\#\text{ladders})\) spaced violations of the first rule even allowing arbitrary link lengths. Thin to this fixed spacing after selecting one witness per bad gap, deleting end neighborhoods. For the second rule a nearby link between noncorresponding gaps has an intervening rung. With that rung make a through exchange, or cap at both ends by two other rungs. One of those different pairings keeps one circuit against any exterior pairing. On disjoint rank neighborhoods this can be done successively, preserving the earlier gains. Thus at most A spaced tests are possible. All the tests bound the number of used D-rungs by **score** on one circuit, irrespective of whether a link is itself ever used at its own maximum.

Declare an original rung regular if both tips are internal in their class ladder and both their adjacent gaps on both rails pass these tests. There are \(O_c(M H^{-.15}+1+(M/T)^2)\) nonregular tips by summing the geometric errors. We retain the **original** class ladder lists as evidence, without requiring that these lists across different classes be disjoint.

Let \(x,x'\) be consecutive original tips, both regular, at score gap at most \(R=H^{1/100}\). Denote their partners by y and \(y'\), their classes by D,E. The lower bounds in [the mixed calculation](heavy_power_ladders.md#interactions-of-widely-different-powers) hold with the stronger score separations D and E. In the class ladder at x, the other site \(x'\) is the next rung site or lies in the next open gap. Thus \(y'\) is either within \(8D^{.2}\) on that same rail or in the corresponding closed gap from y. The same reasoning holds at \(x'\) in reverse. The first alternative at x would give \(E\le R+8D^{.2}\), so \(E^{.2}=o(D^{.2})\) as H grows. The reverse test would place y near \(x'\) or \(y'\), impossible by the D separation. Therefore y and \(y'\) lie in each other's corresponding gaps and the arc joining them has score length at most \(\min(D^{.2},E^{.2})\).

If this arc contains an intervening original tip z, take the first one from y. Aside from \(O_c(M/R)\) consecutive tests we can assume it regular and the y,z score gap at most R. Indeed each tip is tested in at most two directions and the sum of all score gaps is \(O_c(M)\). Use the same pair result on y,z. Its other tip must be in the D gap immediately after x. Since z is also strictly inside the corresponding E gap, the gap restrictions at E place its partner immediately before \(x'\), or on the same rail as \(y'\) within \(8E^{.2}\).
 The latter is impossible since the distance from x to \(y'\) is at least \(\max(D-D^{.2},E-R)\). The intersection of the two required open gaps is contained strictly between x and \(x'\), since their score lengths are \(O_c(M^{.2})\) and \(w(C)\ge cM\). This contradicts adjacency.

Remove the further adjacencies where the gap between the two consecutive images exceeds R at cost \(O_c(M/R)\). The remaining adjacencies can be made partner-invariant by losing at most twice the number already lost. The path components now yield the asserted ladders by [the cyclic adjacency rule](heavy_power_ladders.md#from-cyclic-adjacency-to-disjoint-ladders). In particular a path cannot be paired to itself since a fixpoint or an adjacent exchange would result. For a whole surviving cyclic list use its half-turn and cut at opposite adjacencies. If needed split the two rails together so neither occupies half of C in score. Only a bounded number of additional splits and isolated-tip losses is needed by the gap and total score bounds.

This proves (1). It does not give a single path containing a positive fraction of these rungs. An important additional consequence of *maximizing* a score is that long rungs with distinct tips on one short pair of rails cannot share an off-rim component, which is used in [the logical length estimate](mixed_rim_localization.md).
