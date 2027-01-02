# Almost equal competing price sets and reflected holes on one descent

2 January 2027 UTC. This addresses the **ordinary** version of the narrow branching obstruction. No step here is transferred to a network with an extra merged label. The elementary symmetric difference calculation is finite. Its application to a tree of raw occurrences uses additional price estimates.

## 1. Statement

Take a tree of ordinary raw occurrences in one genuine physical derivation below N. Each parent-to-child step is an immediate raw step. Suppose the maxima of all retained nodes are between q and \((1+\epsilon)q\), with \(0<\epsilon<1/10\) fixed, and this tree contains a subdivision of a full binary tree of depth at least \(\delta q\) for fixed \(\delta>0\). Consider \(q\to\infty\). Use the ordinary comparison assumptions of [EarlyBank §§1,5](EarlyBank.md) and [Astra's vanishing gaps](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/vanishing_gaps.md) at fixed relative tolerance. Specifically require that each such raw menu, with zero included for measuring gaps, has maximum gap \(o(q)\) uniformly. The minimum term is covered by the uniform detour theorem.

There is one occurrence Y retaining a binary subdivision of depth \(\Omega_\delta(q)\), and a list of \(\Omega_\delta(q)\) earlier actual parallel forks on **one** path to Y, with the following properties. Denote by A the menu of Y, p its maximum, and
\[
            e(A)=\max\{a_{i+1}-a_i\}
             \quad\text{in the sorted distinct list }\{0\}\cup A.
\]

1. At every listed fork both alternatives are plain, one raw on two real leads. Their translated terminal sets differ on at most \(C_\delta\) integers. They agree on \(\Omega(q)\) integers by ordinary cardinality. A price of their union participating in **any** dyadic sum with another price of that union must be in the symmetric difference, also for two equal prices.
2. At each such fork let r be the true cumulative reference movement down to Y. The r are distinct positive integers through \(\epsilon q\). For every such r
\[
   \left|\{x\in A:\ \exists y\in A,\quad x+y+2r
                      \text{ is a power of two}\}\right|\le C_\delta.       \tag{1}
\]
These bounds are on the same A. One does not apply them to different prices obtained after changing the selected branch.
3. There is an absolute-in-the-family bound on the largest interval width
\[
                \boxed{\qquad w(A)\le C'_\delta e(A)=o(q).\qquad}             \tag{2}
\]
The list can be chosen to have a positive linear number of entries in **each** of two ranges of r separated by a factor exceeding ten. The overlap argument for (2) uses this separation to handle a price interval at the very top, even when the next power is just above p.
4. In fact A cannot contain **two** disjoint price clusters of total multiplicity greater than the charge at a common reflected sum. At a listed r and a power D, each disjoint pair \(x,y\) with \(x+y=D-2r\) charges both, a fixed point charges one. A price common to the two parallel alternatives is excluded from this role at any scale of D. This is a restriction on prices, with no implication that two arbitrary paths in Y are disjoint.

## 2. Why the genuine nonplain steps are sparse

Use the full binary subdivision from its first branching node. A child step on it has a movement menu of added prices on traversals using the selected raw. Each maximum is bounded by the drop of the through maximum. Thus **all** movement maxima along a descent from that first node sum to at most \(\epsilon q\).

At its first branching node the two large directions cannot coexist in a traversal. There is a genuine closing path for either selected child at cost at most \(2\epsilon q+o(q)\). In parallel take the opposite with its raw at minimum and the selected flanks. In a rigid cut take one traversal through each of the large slots separately at minima away from its distinguished raw. On each shore the paths from the marker end to the two slot ends give a walk joining those ends, from which one keeps a simple path. Its length costs at most the two old shore costs. Traverse the other slot with its large raw at minimum \(o(q)\). All actual flanks and joins for both selected children were included in the two movement budgets. The new closure has no marker and avoids the continuing child openly. A singleton shore pays zero. No old passage through the child is part of the closure.

Suppose some retained line has \(\Omega(q)\) nonplain steps after that first choice. Each permits a difference one or two, using the step theorem of [general_pole_geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). If any of these movements permits a unit, retain it and use arbitrary such pairs on the rest. The sum gives every integer across a width \(\Omega(q)\), since a unit followed by increments one or two leaves no holes. The upper price of this extra sum plus the first closure is through \(3\epsilon q+o(q)\). For a dyadic in \([0.4q,0.8q]\), the residual interval after subtraction is inside \([1,q]\) and has linear width. It meets the last raw's actual menu by the gap input. All chosen flanks are independently usable on that last passage, so we get a true dyadic cycle.

Otherwise these nonplain movements have no unit. Their marker-free remainder after excluding the continuing link is bare: a sibling, any compatible nonbare slot or a nonsingleton incompatible shore would supply a unit. The fixed marked-slot estimate with just the marker and continuing ends marked gives bounded skeleton size. Both caps are bounded, with a change of two at the step. Use the designated-position argument of EarlyBank §5 on this same line, with total movement through \(\epsilon q\), arbitrary undesignated reference choices, and with the two-step pairs at the designated positions. Positive density of such positions produces the forbidden dyadic using two caps and independent intermediate movements. The only metric bound on the other steps in that argument is the summed advance bound. This excludes the second possibility. Thus every retained line has \(o(q)\) nonplain steps uniformly.

## 3. An exact charge for **every** represented dyadic, with no random choice

At a chosen branch of the binary subdivision where one possible child step is nonplain, deliberately follow such a child. At remaining branch points both moves are plain, since a rigid move or a parallel slot with a sibling is nonplain. There are at least \(\delta q-o(q)\) plain binary decisions on the resulting path by §2. At each plain fork let B,C denote the two whole branch price sets, including both genuine leads. Choose the branch with **smaller cardinality**, resolving ties in either direction. Then
\[
             |B\cup C|-\min(|B|,|C|)\ge |B\triangle C|/2 .
\]
Every movement at other steps permits one fixed translation, so cardinality never increases. Hence on this one line
\[
                           \sum |B\triangle C|\le2(1+\epsilon)q.   \tag{3}
\]
This pays for all represented dyadics at a fork at once. Indeed if \(x,y\in B\cup C\) and \(x+y\) is a power, neither can belong to the intersection: otherwise install the one in the intersection opposite the other. The actual paths between the terminals in opposite alternatives are private and form one cycle. When \(x=y\) this excludes a common power as well. Thus (1) follows for **every** later Y on the line at any fork with \(|B\triangle C|\le C_\delta\), by fixing real references along the rest of that line.

Use just the first half of the chosen branching decisions and choose \(C_\delta=\lceil100/\delta\rceil\). At least \(c_\delta q\) such forks remain after dropping charges above this bound. Their strictly increasing positions F, measured at any fixed positive reference movements on the chosen line, lie in an interval of length at most \(\epsilon q\). Each corresponding node still has a complete binary subdivision of depth at least \(\delta q/3\) below it for large q.

## 4. Two separated ranges of ancestor positions

Write \(l\ge c_\delta q\) for the list size just obtained, rounding down if needed. Keep the first quarter as the far list. Partition the F range \([0,q]\) into intervals of length \(l/100\). Some interval contains at least \(c'_\delta q\) of the **last** quarter of the list. Choose the last such fork in that interval as Y. The earlier half of the chosen group has distances \(r=F_Y-F_i\) bounded above by \(l/100\) and below by a fixed positive multiple of q by integer spacing. The far list has distances at least \(l/3\). These are the two promised ranges. The same choices of pre-fork lengths work for all x,y in A because all these trajectories end in the very same raw Y.

Take a constant \(\xi>0\) sufficiently small depending only on \(\delta\), so even the smallest near distance exceeds \(10\xi q\), with \(\xi<1/100\). For **any** \(a\in[0,p]\) call a listed r good when a dyadic D belongs to
\[
                   [a+2r+\xi q,\ a+2r+p-\xi q].
\]
At least one of the two entire lists is good for this a. Indeed at a bad r the largest power P below the left endpoint satisfies
\[
           (a+2r+p-\xi q)/2<P<a+2r+\xi q .
\]
Consequently \(a+2r>p-3\xi q\) and \(p-2\xi q<P\le p+(2\epsilon+\xi)q\). There can be at most one power in this last range since \(p\ge q\). Bad near and far values would therefore give
\[
                   r_{\rm far}<2r_{\rm near}-(p-a)/2+
                                                3\xi q/2 ,
\]
contrary to their separation. The comparisons involve the actual integer powers, with the lower endpoint already large. No uniformity over a continuous family of independently chosen paths is needed.

## 5. Charge all the prices opposite an interval

If \([a,a+w]\) is an actual interval of A, take \(w_0=\lfloor\min(w,\xi q/2)\rfloor\). For every good r and one of its eligible D the integer interval
\[
                       [D-2r-a-w_0,\ D-2r-a]                    \tag{4}
\]
lies in \([1,p]\). Each of its A prices is in the exceptional set of (1), since the complementary price in \([a,a+w_0]\) is also available. Hence it contains at most \(C_\delta\) A prices. The gap definition gives \(w_0\le(C_\delta+1)e(A)\) by including the bracketing gaps. Since \(e(A)=o(q)\), the cutoff at \(\xi q/2\) is inactive for large q. This proves (2).

More locally, if \(w\to\infty\) on this very occurrence, a linear number of the **different** reflected intervals in (4) have a bounded count on a window of width w. Indeed there are only \(O_\delta(1)\) possible powers between \(20\xi q\) and \(3q\), so a positive linear sublist has the same one. Their left endpoints are distinct. In particular A has \(\Omega_\delta(q)\) missing integers, each in a missing run of length at least \(w/(2(C_\delta+1))-1\). To verify the last inference take a maximal disjoint subfamily of (4), of size \(\gtrsim_\delta q/(w+1)\) by greedy interval packing. Each has a gap containing at least \((w+1-C_\delta)/(C_\delta+1)\) consecutive missing integers. Disjointness counts the **sites** once, not the maximal runs. The gap input concerns only the maximum gap, so it does not refute these distributed omissions.

In particular for the largest w, which grows by finite_private, near equality requires the following in **one** ordinary body Y: a full linear-depth subdivision of close-price forks, many earlier near-equal twin menus, a vanishing relative width, and many genuinely absent prices lying in holes of the order of that width. By substitution every descendant also has width at most w, even on an unused branch. This last statement concerns maxima of intervals, not a shared absolute location of all those holes.

## 6. Domain

This argument applies directly to the ordinary raw alternative of [NarrowForks](NarrowForks.md). For the unmarked reduced-side type use NarrowForks §7 first. A comparison with one extra merged vertex, or a through network whose internal vertices are not full, does not qualify for §2. For both types [MixedTwins](MixedTwins.md) proves a separate finite reflection estimate, including a path that uses a restored label. Without a further small-hole theorem or a contradiction to the parallel catalogs they remain necessary conditions.
