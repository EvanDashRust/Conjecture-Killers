# One return at the merged contact restricts an entire list of rival prices

2 January 2027 UTC. Conditional structural theorem for the second case of [NarrowForks](NarrowForks.md). The only asymptotic input to the price calculation is the short arm in §2. In particular no vanishing-gap, cardinality or interval theorem is assumed on the network after v is removed.

## 1. Two remaining alternatives

Use an actual **marked** tree from NarrowForks with \(q\asymp\sqrt L\), measured maxima in \([q,(1+\epsilon)q]\), \(0<\epsilon<1/10\), and a subdivision of a complete binary tree of depth at least \(\delta q\) for fixed \(\delta>0\). All occurrences in that tree use the **same successful identification** v. The claim uses the guarded detour input in §2 at the strict test. For sufficiently large q, pass to a further branching node retaining depth at least \(c_\delta q\). One of the following holds.

* **No unit.** There is no pair of consecutive integers in its measured menu, hence none in any descendant's measured menu. In the physical expansion no measured link can include a nonbridge ordinary block on its two-contact chain, under the ordinary unit theorem. All full ordinary slots in this measured part are bare.
* **Bounded count with exact equality at every remaining fork.** The retained measured menu has size at most \(K_\delta\), an absolute-in-\(\delta\) constant, and contains a unit pair. On a further subdivision of depth at least \(c'_\delta q\), at each fork the two continuing menus are the same set as the parent's after translation by their true flank prices. On each step including the intervening unary ones the movement menu to the selected child consists of just **one** integer. In particular every fork of this further subdivision is a **bundle**, even though general rigid three-edge cuts were initially allowed.

In the last alternative an occurrence with a pure unit pair can still have unboundedly many paths. A bound on the number of its distinct prices does not count those paths. We do not bound prices in the first alternative merely from absence of a unit.

More generally on **any** one line of the original full subdivision take the first \(h=\lfloor\delta q/2\rfloor\) branching decisions. At each let \(A_i\) be the entire measured menu of the unused immediate competing direction. Write \(w_i\) for its longest consecutive interval width. Then
\[
                          \sum_{i=1}^{h}w_i\le 100q .            \tag{1}
\]
If at least \(\alpha q\) of the menus have a unit difference for fixed \(\alpha>0\), one also has
\[
                          \sum_{i=1}^{h}|A_i|\ll_{\delta,\alpha}q . \tag{2}
\]
The assertion is about the **sum** of separate price counts across private competitors. It is stronger than a statement about the number of prices in their union.

## 2. Access from either terminal to v

Each of the h unused directions has another fork below it in the same marked regime. In its test all open sites are full, v has degree at least three and the poles are the only possible lows. Its measured part consists of genuine through links in D. Call a tail a path from v stopping at the first site of this measured part. Every such first site is an internal named site, since the procedure of [LocalBlockCount §4](LocalBlockCount.md#4-a-small-list-of-exceptional-skeletons) assigns the hanging material and all exterior slots only there.

There exist two tails with different first sites and disjoint apart from v. Take one incidence in each of the two continuing children of the **next fork**. It reaches its own internal named site by the attached component, or directly by its slot. The children's open supports are private. Join these first sites by any simple measured path inside the unused direction. The two tails are now on a cycle with v, in a nonbridge block Q of this one test. Q has at most four bivalents. Indeed at most two lows were originally available, and each damaged joint of Q has a different hanging component containing an original low off the joint, by restoring that joint and pruning if a leaf in the strict comparison.

For one of those first sites t the maximum price from v to t in Q is \(O(L)\). Split v back to the actual name on its single used incidence. The remainder of the path lies in the ordinary material of the current component with genuine slots. In the original physical puncture it avoids the initial cut until that last edge to a name, and inside a light-side restart it is a subpath of the strict comparison with at most two initial cut names restored. The same argument applies to all hanging material attached here. Thus \(4L+20\) suffices, by the accounting of [NarrowForks §2](NarrowForks.md#2-retain-the-actual-weights).

Use [Mabel radial_uniform_detour §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/6361e0ed2798a09ce183a41ce8253220bcdab257/Research/Erdos64/work/mabel_ii/expansion/radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) on Q, with all its hereditary, local and limiting hypotheses, at arbitrary terminals v,t. Q is strict, even when the comparison identifying v is not a subgraph of the original minimum. For every fixed tolerance \(\eta>0\) its distance is at most \(\eta(4L+20)+5C_\eta\). Thus some tail has price \(o(L)=o(q^2)\), uniformly over these choices. To reach either pole without the other, append the appropriate part of one measured traversal through the first site of this tail, of cost at most \(1.1q\). Every named site in the measured network lies on such a traversal. This proves the required short access to either pole, separately.

Only **two** opposing directions will use this conclusion per line. One may replace the analytic input by the explicit condition that the two chosen end accesses total at most \(hq/100\) for large q. Everything after this step is finite.

## 3. The two paths past the forks advance strictly on both sides

Throughout the chosen line fix two reference paths to the continuing direction. In a rigid fork use the paths on each shore from the marker to the continuing contact **through the rival contact**, as in [Mabel fork_corridor §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/6361e0ed2798a09ce183a41ce8253220bcdab257/Research/Erdos64/work/mabel_ii/expansion/fork_corridor.md#3-coordinates-that-do-not-charge-an-extra-approach). On a nonsingleton shore the three contacts are distinct and the two-fan from the middle contact exists. A singleton uses a trivial path. Use the two trivial paths at a bundle. At intermediate steps take any traversal containing the continuing link, stopping on both sides at that link. Use actual fixed physical paths on each needed link. Concatenation yields two disjoint paths, oriented by the arriving contacts. To check simplicity one can finish at the very last child by a measured passage and substitute upwards. Their combined length is at most \(\epsilon q\) by telescoping the true price drops.

The two poles of each rival lie on those paths, one on each. **Consecutive listed rival poles advance strictly on each path.** This requires an extra check here since there need be no physical leads. On a nonsingleton shore there is already a positive suffix after the rival contact. On a singleton shore or in a bundle the contact is the incoming pole. Each direction uses one distinct D incidence there, so the continuing side has degree exactly one at this site by the clipping of [LocalBlockCount §5](LocalBlockCount.md#5-why-two-exceptional-incidence-counts-cost-only-once). If it remained the incoming pole all the way to the next fork, that fork would need degree at least two there, impossible by nesting. If it ceases to be a pole the corresponding reference path has advanced by at least one. This proves the claim, also at transitions across a series string of zero movement on one side. An orientation swap in a later local description does not change the two physical paths.

Consequently each rival may be used as a crossing private off its own two tips. Its measured open part misses both reference paths and all other rival interiors. A short v access in it ending at just one tip also misses the other path and the other open supports, with v as the only extra common point. Simplicity for all the selections below holds inside a **single** folded graph.

## 4. A finite interval exclusion on small sublists

Take the first and last rivals as the two short accesses at the **first** reference path. Between them follow that path as default. Group the intervening rivals into adjacent pairs, leaving at most one unused. Write \(m=\lfloor(h-2)/2\rfloor\). For any such pair i,j in order, replace the segment of the first path between their tips by crossing i, taking the second path between the corresponding tips, and crossing j back. The choices to make or omit these changes are independent by §3. Together with the two arms the result is a simple cycle. These cycles all use v **exactly once**.

A pair installed at both measured maxima has increment over default in
\[
              [2q-\epsilon q,2(1+\epsilon)q+\epsilon q]
                                 \subseteq [1.9q,2.3q].
\]
The lower bound uses the total length of the first path and the upper bound that of the second. The default cycle costs \(o(q^2)+\epsilon q\), in particular at most \(mq/10\) for large q. This also follows from the explicit finite access cap.

Take **any** set of at most \(m/5\) pairs, install them and allow all their independent crossing prices. The sum of their \(A_i\) cannot contain an integer interval of width \(3q\) or more. Indeed translate it by the two accesses and all the fixed reference segments in this first cycle. Its bottom b is positive and through \(mq/10+2.3qm/5\). Add the remaining pairs successively at their maxima. The translated intervals overlap at every step and the last upper endpoint exceeds \(2b\), since at least \(4m/5\) new increments of \(1.9q\) are available. Thus a true dyadic occurs. This contradicts the successful test at the top of the occurrence tree.

This conclusion uses a **sum of menus**, with exactly the same placement of the two arms throughout. In particular it also applies if only one crossing per installed pair is varied. A free path through many rivals without access to v would not supply the finite interval exclusion.

## 5. Consequences for the sum of the widths and counts

Partition the m pairs into six groups as evenly as possible, each of size at most \(m/5\) for large m. In each group the sum contains the sum of all individual longest intervals, so that the sum of their widths is below \(3q\). Adding at most three omitted rivals, of widths through \(1.1q\) each, proves (1) with slack.

For (2), partition as evenly as possible into twenty groups and select one group containing the most menus with a unit difference. It supplies an initial consecutive interval of width \(b\ge\alpha q/40\) for large q by fixing a unit pair in each such menu and making all those choices independently. Combine this group with **one** other group at a time, still within \(m/5\). In any menu of the other group partition \([1,1.1q]\) into \(T=O_\alpha(1)\) subintervals of lengths at most b. A most populated subinterval contains at least \(|A_i|/T\) prices. Adding them to an interval of width b enlarges it by at least \(|A_i|/T-1\), since their span is at most b and at least their count minus one. Repeat, keeping the previous guaranteed interval at each step. By §4 the total growth stays below \(3q\). This bounds the aggregate number of prices outside the initial group by \(O_\alpha(q+h)\).

For the initial group itself, distribute its pairs into two parts with at least \(b/3-2\) available unit choices each, by accumulating whole pairs until half the choices are reached. A pair accounts for at most two. Use each part as the initial interval for the other and repeat the same argument. The omitted rivals cost at most \(3.3q\) prices. This proves (2), since \(h=O(q)\) by depth.

## 6. From average cost to the type of one whole subtree

If any of the first h unused directions on a fixed line has no unit, take that direction. Its projection gives the first case of §1, still with depth at least \(\delta q/3\). A unit in a descendant translates to a unit in that direction by a single template. Any measured two-contact slot with full internal stars decomposes into a chain of bridges and ordinary bodies by the one-joint comparison, as in [NarrowForks §7](NarrowForks.md#7-removing-the-unmarked-reduced-side-qualification). A nonbridge term has a unit by [Astra spare_unit](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/spare_unit.md), and more than one bridge without a nonbridge term would leave a low interior. Thus these full slots are bare in the absence of a unit. This does not apply to an arbitrary measured D side with attachments.

Otherwise all h have a unit. Equation (2) gives an unused direction with \(|A_i|\le K_\delta\) still supporting depth at least \(\delta q/3\). In this subtree the price count is nonincreasing on descent. If at any passage to a further large subdivision one finds a menu without a unit one can take the first outcome again.

Here is the precise stabilization argument. Start at a branching node of the supplied subdivision with remaining depth r and count at most K. If a lower branching node through the first \(\lfloor r/2\rfloor\) levels has smaller count, start there instead. This happens at most \(K-1\) times, leaving a positive fraction of the original depth depending only on K. Otherwise all branching nodes through that half have the same count. Retain that half, including the terminal nodes there. Every intermediate step has equal counts as well. If a no-unit node is encountered at a restart, take the first alternative. At equal count a translated child exhausts the parent's entire measured menu. Two different translations of the same finite nonempty child cannot both do this. Thus each indicated movement is constant and the unit, when present, persists all the way down. The argument requires equal count **before** choosing a translation. No identity of unordered supports is inferred from near equality alone.

Finally suppose such a fork were rigid. There is a nonsingleton shore with distinct marker, f and g contacts \(a,x,y\). All measured \(a,x\) path lengths there must be identical, since fixing the other shore and installing f allows any of these choices as movements. Likewise for \(a,y\). But in this 2-connected shore there is an \(a,x\) path through y, and an \(a,y\) path through x. After whole-slot lifts the first common length must exceed the second and vice versa. This contradiction proves the bundle assertion. It leaves the possibility of intermediate rigid steps with just one chosen direction. No corresponding assertion is made about rigidity in the first alternative.

The conclusion restricts simultaneous realizability in the comparison after a successful fold. It gives no unconditional vertex ceiling. The outstanding cases are a long measured network without a unit change, and exact parallel alternatives with bounded price count supplied by the same repeated translations.
