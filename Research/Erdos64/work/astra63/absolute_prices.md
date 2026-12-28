# Polynomial control of true prices without a relative gap hypothesis

Take a least-order ordinary body X below the one-defect minimum N failing [the two-lead singleton test](bounded_gap_singleton.md). Fix its real derivation and let M be the largest **logical circumference**, after opening each marker. Write W for the maximum of one and **all** qualifying widths on its nonbare slots. Take \(M\ge3\). The [modular width argument](width_without_gaps.md) gives
\[
                     W\le32\cdot10^8 M^{17}<2^{32}M^{17}.
\]
Here is a direct consequence with no input ratio, slope or maximum degree. Put \(T=M^2W\), \(H=128T^2\). Then

1. Every raw body menu and slot menu has maximum consecutive **absolute gap** at most T.
2. Every root-to-leaf chain has fewer than H steps.
3. All true physical through prices, including the maximum in X itself, are at most
   \[
                           2^{11}T^4\le 2^{139} M^{76}.           \tag{1}
   \]

Thus the number of powers used to charge proper label-to-label passages on at most k logical edges is at most
\[
             141+\lceil\log_2 k\rceil+76\lceil\log_2 M\rceil .
\]
This holds without a fixed relative gap bound on the tested real passages. The search supplying a uniform **logical test length** k in [finite folds](finite_apex_folds.md) still uses fixed R. These two uses must stay separate.

## Absolute gaps and height

Every bare slot has price one and every nonbare one has a true minimum at most W. The [simple path bound](exceptional_price_bound.md#a-low-realization-on-every-slot) gives at most \(M^2\) logical edges on any simple terminal route. At any individual body its raw menu is a union over routes of sums of the through menus of the true slots. A slot in turn is a sum of raw body menus plus the actual unit joins. An identification has cost zero. Every route minimum is at most T.

Induct from the leaves. The sum of finite integer menus of gaps at most T again has gaps at most T. At any representation below the maximum, raise a nonmaximal coordinate by one available step. A union of such menus with all their minima at most T also has gaps at most T. From any value below the union maximum, take a menu having a greater value. If its minimum is greater, one can jump to it at cost at most T. Otherwise its own next price above the given value costs at most T more. This proves the absolute bound at every occurrence.

In particular the [finite clock](exceptional_price_bound.md#an-explicit-height-bound) applies. For explicitness, choose a raw qualifying interval for every child, work at its lower price and add the actual joins. The resulting slot interval has excess at least one, hence its lower price is at most W by the choice over **all** qualifying widths. Every baseline route or circuit therefore costs at most T. The step and cap argument of the clock uses this baseline bound, the two-mark and spare-step results cited there, and no fixed gap ratio. It gives the height claimed above.

## Stop at the first large level

Choose one true maximizing route at the root and recursively at all children that it traverses. Use occurrences of bodies, so these choices form a tree. Expand level by level, starting with just the root. At any stage the root menu contains an independent sum consisting of F unit edges already exposed and the raw menus of the unexpanded bodies at this level. Its maximum is the **true root maximum** p. This follows by induction using privacy at every join. Let \(d_i,p_i\) be the actual extrema of the current frontier menus.

Expanding a single node increases \(D=F+\sum_i d_i\) by at most T. Indeed the chosen route evaluated at child minima has price at most T, including all ordinary joins. Initially \(D\le T\). Stop at the first empty frontier or the first frontier with at least \(2T\) members. Every earlier level had fewer than \(2T\) members, so
\[
                 D\le T+2T(H+1)T\le259T^4 .
\]
The empty case gives \(p=D\).

Otherwise choose disjoint sets A and B of T frontier members each. These are proper ordinary children, so each has a raw interval of excess at least three. Use A at its intervals, retaining all F units. The width is at least T. Each other frontier menu can now be added in full by the absolute gap bound. Since raw X has no interval of excess at least three, the resulting interval satisfies
\[
         -F+3T+\sum_{i\notin A}(p_i-2d_i)\le2 .
\]
Thus \(\sum_{i\notin A}p_i\le 2D+2\). Repeat separately reserving B. Every frontier maximum is covered at least once. It follows that
\[
                             p\le5D+4\le 2^{11}T^4.
\]
There is no need to compare two physical maxima of alternative routes at the same time. Every slot in an opened body lies on a logical terminal route, so the root maximum bounds the maxima even at occurrences outside the maximizing tree. This proves (1).

## Consequence for a claimed finite reduction

No large-gap escape is needed for the **physical order calculation once M is known**. Given an independent integer cap m for M, every such X has physical order at most
\[
                         2\cdot 3^{\,4(2^{139}m^{76})^2+1}
\]
by the [price-to-order estimate](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). No estimate on logical degree or on the ratio of atom orders is used. A bad relative gap has not been ruled out. In particular, choosing a different R growing with a conjectured m in a search which requires fixed R does not prove the existence of this independent m.

## Scope of the checks

The [directed-step review](band_review.md), [modular comparison review](modular_review.md) and [width review](width_review.md) audit the main transfers. The combinatorial prerequisites, including [site deficit](site_deficit.md), [the two-mark step](two_mark_step.md) and [the spare step](fixed_two_spare_step.md), remain written or computer-assisted inputs. These are not Lean-certified deductions.

Replay the following with Python 3.10 or later and assertions enabled.

~~~sh
python -B check_directed_bands.py
python -B check_band_descent.py
python -B check_absolute_prices.py
~~~

Compare the [orientation](check_directed_bands.txt), [modular and hybrid](check_band_descent.txt) and [gap and frontier](check_absolute_prices.txt) receipts. The last control checks the sum and union rules, independent interval additions against explicit sumsets, the stopping ledger on varying branching counts and the power budgets. The synthetic menus and trees are not asserted to be physical bodies.
