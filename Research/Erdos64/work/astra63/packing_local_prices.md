# Preserving exact local longestness in a packing

**Written theorem.** Use the partial logical graphs with sparse damage, complete real slots, fixed circuit mean \(\Lambda\), and all notation after bridge deletion from [the packing cost proof](packing_circuit_cost.md#application-to-sparse-damage-with-physical-prices). No choice in a slot is offered by a virtual edge. After passing to a subsequence one can choose a packing with

* \(h=o(m),\quad a=\Theta(a_h)=\Theta(m)\), where a and m count the logical and expanded vertices covered and \(a_h\) is the maximum logical coverage of any h paths,
* the [return estimate](packing_circuit_cost.md#simultaneous-return-budget) with right side \(O_\Lambda(a_h)=O(m)\),
* fixed-factor comparisons for preserving the two ends of the formal concatenation, and **ordinary exact** optimality at every bounded physical replacement inside a member avoiding the remaining packing, as detailed below.

This improves on the bonus comparison for testing the rooted physical lines. In particular it avoids changing the local detour or metric-speed inequalities.

## Keep one set of possible endpoints

Take an unweighted optimum with at most h paths. Fix the set U of its end vertices, counting a singleton once. In each new optimization allow **any** pairing, any subset of these ends, and at most h paths. Require all ends in U, including at singletons. Require disjoint logical vertices. Allow an unused member of U to be internal on another path.

For each integer \(T\ge1\) take a packing maximizing the sum of its path orders with each real slot charged
\[
           w_T(p)=\min(p,T)+\epsilon(p-T)_+,\qquad
           C=88\Lambda+1,\quad \epsilon=1/(16C).
\]
That is, add one per path to the sum of all charged edges. Break ties arbitrarily. Each slot is realized at its physical maximum p. Thus the reference score is at least \(a_h\) by the unweighted choice, and at most the actual physical coverage \(m\le C a_h\) by [the cost theorem](packing_circuit_cost.md).

## A fixed union charge prevents escape at every cutoff

Pass to simultaneous limits \(f(T)\) of the logical coverages of these optimizers divided by \(a_h\), for each fixed integer T. Then
\[
                             \liminf_{T\to\infty} f(T)>0.        \tag{1}
\]
Suppose otherwise. Fix an integer \(r> 4C\) and put \(D=\lceil16C\rceil\). Choose fixed thresholds \(T_1<\cdots<T_r\), with \(T_0=1\), so that \(T_j>D T_{j-1}\) and
\[
              f(T_j)<\frac1{32 r D T_{j-1}}.
\]
For large indices the jth packing covers at most \(a_h/(16 r D T_{j-1})\) sites. The score for path starts and prices at most \(D T_{j-1}\) is therefore at most \(a_h/16\). Prices above \(D T_j\) contribute at most \((1/D+\epsilon)C a_h\le a_h/8\). Consequently \(p\)-mass at least \(a_h/2\) occurs in **each** of the disjoint bands \((D T_{j-1},D T_j]\), on edges of the jth packing.

Apply the [forest construction](packing_circuit_cost.md#a-forest-and-its-segments) to the single original unweighted optimum. Its union has at most \(88a_h\) edges with every tree edge cyclic. It contains all of U in a single tree per touched component. Add all r optimizers. This adds at most \(a_h\) edges by the assumed small coverages. Every edge of every optimizer is cyclic in this union, since its path begins and ends in the same tree and the tree edges already have witnesses. Thus the even-set charge bounds the **distinct** such edges by \(89\Lambda a_h\) in total p-mass. But the disjoint bands alone cost at least \(r a_h/2>89\Lambda a_h\). This proves (1).

Now let \(T=T_i\to\infty\) sufficiently slowly along the subsequence to retain a fixed positive lower bound on the logical coverage fraction. This proves the asserted proportions and supplies a diverging scale of exact comparisons. The constants asserting positive coverage may depend on the subsequence. No claim about a preassigned rate of cutoff growth is needed.

## Two distance comparisons

Order and orient the packed paths arbitrarily, joining successive ones by distinguished formal unit edges. An alternative simple logical path in this augmentation with the same two outer ends, using any subset of the formal edges, splits on deleting them into at most h admissible paths. All their ends belong to U. Its charged length plus one equals their score if restored at slot maxima. Thus no such path improves the charged length. In particular any switch retaining the remaining sections and replacing total physical length s can insert at most \(s/\epsilon\) physical edges. For a switch at logical vertices this follows from \(\epsilon p\le w_T(p)\le p\), canceling the unchanged sections and charging every new slot at its maximum. It also holds for deleting and adding formal edges at unit value. The comparison uses those edges **only** in the path optimization.

Here is the exact local version. Take an interval of a physical reference member with both ends possibly inside slots, meeting only slots of price at most \(T_i\). An alternative physical path of at most \(T_i\) edges with the same endpoints, disjoint internally from all surviving parts of the packing, cannot be longer than this interval.

Indeed the entire new member has logical endpoints. Each visit to a slot uses a through route once, since the interior is private and the endpoints of the member are logical. The new logical projection is simple, with its logical sites disjoint from every other member. Unchanged visits cancel. A changed slot of the old member meeting the interval has price at most \(T_i\), so the whole old visit was charged exactly. A new visit to such a slot, including a retained prefix or suffix, is charged at its maximum which dominates the new actual length. A newly entered slot used only on the alternate path is charged at least its actual used length, since that length is at most \(T_i\). Hence a physical improvement would give a strict score improvement. If the interval end is a logical site there is no need to include a neighboring untouched slot.

In the designated line transfer one may [clip](controlled_skeleton.md#localizing-physical-paths-without-a-hidden-volume-assumption) at a further slowly increasing price at most \(T_i\). The retained prices can be made uniformly integrable by taking limits of the price histograms on scale m and a slow diagonal, since the total traversal cost is at most m. There are \(o(m)\) clips and breaks. Keep the logical sites and exclude both ends of a clip in the sparse cuts. This leaves a positive fraction of logical sites on a designated order \(\Theta(m)\). Every bounded local improvement in a surviving physical line avoiding all other line sites is therefore tested with **unmodified** prices. The old argument must still be applied to get the localization and to transfer the witness away from all removed sites.

This choice does not permit replacing a smallest member by an arbitrary path with ends outside U. Nor does it pay the cost of travel along a virtual edge in a physical cycle. Those distinctions are important at large price scales.

## Controls

Run [check_packing_cost.py](check_packing_cost.py) with Python assertions on for the [recorded results](check_packing_cost.txt). The interval test enumerates all six-site covers, including ones needing both interior colors. The end-set test takes the nonempty bridgeless five-site inputs, deterministic positive weights, one or two paths, all allowed end sets arising from logical optima and three cutoffs. It uses a larger discount factor of one quarter to test the switch comparison independently of the subsequence proof. Unchanged edges cancel. In the tested alternatives with all newly used slots below or at the cutoff, no physical improvement was possible. Outside this condition improvements did occur. These checks do not prove convergence or the packing bound.
