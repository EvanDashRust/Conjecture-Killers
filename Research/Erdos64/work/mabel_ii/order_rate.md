# Logical order is subexponential in M

1 January 2027 UTC. This applies [the rooted target theorem](rooted_volume.md) and then charges all physical expansions. The logical estimate in §1 is a self-contained route from a more general rooted-graph statement. For simple rigid skeletons the [earlier unrestricted theorem](../astra63/unrestricted_log_volume.md) already gives stronger asymptotics than (2), and [the side detour](side_detour.md) improves them further. The physical estimates below only require subexponential logical order. The last step uses the three-edge theorem and a reflected calculation at **opposing** alternatives of genuine binary forks. There is no price-count hypothesis on the input bodies. There is still no bound on M.

## 1. At the actual skeleton

Take an ordinary derivation strictly below N. In one rigid opening X let b be the marker-free logical circumference and r the largest real slot maximum. Set
\[
                 B=\max(16,4(b+1),\lceil\log_2(2+r)\rceil).
\]
Then, with the explicit F in [rooted volume (2)](rooted_volume.md#1-setting-and-estimate),
\[
                               |X|\le b F(B).                              \tag{1}
\]
Split along the real cycle Z through the two marker ends as in [slot counts §1](slot_counts.md#1-component-accounting). In each final T keep the sites and only the real edges of X induced on them. Use as \(S_0\) the retained Z sites. There are at most b of these and at least three. Every site outside \(S_0\) retains all its real incident slots: all split pairs lie on Z. The full physical graph there is a subgraph of the ordinary body. The graph with new edges retained is a triangle or a 3-connected graph of unweighted circumference at most b. By [Locke's path covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) its longest path has at most \(5b/2\) edges. In particular this holds for the real subgraph. This verifies the requirements for (1). We do not need a path bound in the original X comparable to b when it has two-vertex cuts.

Now take M over all openings of the derivation. With the [price estimate](smooth_slices.md#1-result-and-scales) and [minimum pricing](../astra63/cardinality_prices.md), \(r\le R=O(M\log(2M)(\log\log(16+M))^{3/2})\). Thus uniformly over the individual openings,
\[
                           \boxed{\quad |X|=2^{O(M/\log(2M))} .\quad}       \tag{2}
\]
A dipole is immediate. The argument at explicit \(b,r\) does not use the price estimate. Notice the order of one opening counts only real logical sites. It cannot include all the sites inside a single very large slot.

We also need a bound at terminal length P, independently of M. At the top of a raw body with longest terminal path P we have \(r\le P\) and \(b\le2P\). Indeed two disjoint approaches from the ports to any physical cycle give two terminal paths covering it. Applying (1) with these enlarged parameters gives an explicit bound
\[
                   g(P)=2(P+1)F(16(P+1))=2^{O(P/\log(2P))}
\]
on the order of the top opening, including a dipole. Each opening has at most twice its order many edges by 2-degeneracy, each holding at most P children.

## 2. The rate for physical terminal order

Let \(n(P)\) be the maximum order of a raw with terminal maximum P, zero for a vacant class. Finiteness for each P follows already from [the crude bound](expanded_order.md#2-induction-on-the-longest-terminal-price). We first have
\[
                                 n(P)=O(2^{P/2}).                          \tag{3}
\]
Every child has maximum at most \(P-2\). There are at most two children above \(P/2\), since there are at most two such positions by [three-edge selection](slot_counts.md#4-layer-counts) and the children in one position add. Divide by \(2^{P/2}\) and let \(V(P)=\max(1,\max_{j\le P} n(j)2^{-j/2})\). The two large children together cost at most \(V(P-1)\). Including the smaller children and skeleton gives
\[
                    V(P)\le V(P-1)(1+(2P+1)g(P)2^{-P/4}).
\]
The product is finite by the subexponential estimate, proving (3).

In fact for some absolute \(\epsilon>0\),
\[
                           \boxed{\quad n(P)=O(2^{(1/2-\epsilon)P}).\quad}   \tag{4}
\]
The improvement below uses no quantitative value of a density tolerance.

### Which steps can have drop two?

The drop here is the **difference of true terminal maxima**, including when we follow a child on a nonmaximizing route. A step with drop two is a plain parallel step, meaning a single child in the chosen alternative with two exterior leads. For such a step the movement is two. A parallel step with further terms in that alternative has larger drop. Here is the check for a rigid node, writing e for the marker and f for the position containing the child.

If f meets e, deleting their common end leaves a 2-connected graph. Between the two opposite ends one can go by at least two edges. Together with the lead at the common end this costs at least three. If disjoint, use a cycle through e and f in the completion. A total drop of two would force both connecting tracks to be unit edges. A component off these four endpoints has at least three contacts there, hence can replace one of the two tracks by a path of at least two steps, keeping e,f. If there is no component, the completion is \(K_4\). Both pairings then work, so all four track edges have true maximum one. They give a genuine square, impossible. This proves the assertion.

On a drop-two step the parent menu contains the child's menu shifted by two, and also at least one further price. Indeed in the opposite branch a unit is new by size. A nontrivial opposite branch offers a power by [the plain step comparison](../astra63/general_pole_geometry.md#a-maximizing-descent). For clarity, remove its two outer leads and put a fresh bivalent between the inward ends of its ordinary chain. This is smaller than the parent, with other sites full. A forced dyadic opens to the desired price including both leads. If the continuing side offered that power too, the two sides would give a doubled dyadic on a simple cycle. On any other step we only need nondecrease of cardinality upward, by fixing a route and all prices outside the child.

### Extracting the large family of equal-depth descents

Suppose (4) fails. By (3), pass to \(P\to\infty\) with at least \(2^{P/2-o(P)}\) physical sites. There are at least \(2^{P/2-o(P)}\) raw nodes in the derivation since each node accounts for at most \(\max_{j\le P}g(j)=2^{o(P)}\) sites. Choose a common depth d with that many nodes on the same exponential scale. Every descent step costs at least two, so \(d=P/2-o(P)\).

At each node order its children deterministically. Record the positions of steps down to a child of price at most half the current price p, and the index of the chosen child there. There are at most \(\log_2 P\) such steps. The positions have \(2^{O(\log^2(2P))}\) possibilities. To make the indices decodable use a separate fixed-size field for the i-th such step of length
\[
                   \left\lceil\log_2\left(2Q_i
                         \max_{1\le a\le Q_i}g(a)+1\right)\right\rceil,
               \qquad Q_i=\lfloor P/2^{i-1}\rfloor .
\]
This dominates the choices since p has already halved at least \(i-1\) times. Their sum is \(o(P)\), by the geometric series and \(g(a)=2^{o(a)}\). Thus one common record still has \(2^{P/2-o(P)}\) distinct paths. Off the recorded positions each has at most two choices by the same three-edge selection as in §2.

In this tree of prefixes, at each split take the larger of the two classes by number of surviving paths. The resulting ray has at least \(P/2-o(P)\) splits. It cannot have fewer, since the class size drops by a factor at most two at any split, and ends at one. Every retained path has
\[
                        \sum_{\rm steps}(\text{drop}-2)\le P-2d=o(P).
\]
In particular all but \(o(P)\) steps on any one are drop-two steps, uniformly.

### Opposing prices on one ray

At a splitting position i on the chosen ray, numbered starting at zero, where the selected step has drop two, the other choice is in the **opposite** alternative. Indeed the selected alternative is plain. That other choice has its own continuation to depth d in the retained family. If \(B_i\) is the entire opposing alternative menu, fixing its remaining prices gives
\[
                   |B_i|\ge d-i-1-o(P),\qquad
                   b_i=\max B_i\le P-2i .
\]
The first inequality counts the drop-two gains on that other continuation. Thus at the \(\Omega(P)\) such splits with \(i\le d/2\), \(b_i\asymp P\) and \(|B_i|\ge b_i/2-o(P)\). The continuations certify the individual cardinalities. They do not have to meet one another anywhere.

For each step on the chosen ray fix a realization of its advance, using the two leads at every tested plain step. Let \(x_i\) be the cumulative advances before step i, strictly increasing integers of span at most P because each advance is at most the drop. For two tested positions \(i<j\), every length
\[
                              B_i+B_j+x_j-x_i
\]
is a genuine cycle length. Use the opposite at i, close through the chosen leads there and follow the fixed intermediate movements to take the opposite at j. This is [the physical plain comparison](../astra63/half_branch.md#4-the-exterior-lower-bound-on-all-windows) and uses only one such pair at a time. Both opposing menus remain free on this cycle. The [one-count fan bound](count_fan.md#3-one-count-at-each-independent-radius) now gives \(o(P)\) positions, a contradiction. This proves (4).

## 3. Physical order and the bivalent comparison

Write b now for an upper bound on the **physical** circumference of an ordinary body. Follow the possible single child with terminal maximum above \(b/2\) as in [the expansion argument](expanded_order.md#3-the-physical-circumference-estimate). There are at most \(b+1\) visited nodes. Each has at most \(bF(4(b+1)+16)\) skeleton sites by (1), since its own real slot prices and logical circumference are at most b. A dipole also fits. There are at most twice this many slots, each with at most b children. The other children have terminal maxima at most \(b/2\). By (4) and absorption of the subexponential factor, for some \(\delta>0\),
\[
               |Y|=O(2^{(1/4-\delta)b}),\qquad
                     N=O(2^{(1/4-\delta)R})                             \tag{5}
\]
in the respective body and genuine bivalent-ring cases, decreasing \(\delta\) if necessary. For the ring use [the polynomial block count](expanded_order.md#4-a-computable-comparison-for-the-bivalent-ring-from-r). The comparison still has an exponential term. The logical bound (2) alone would not license dropping it. The rate (5) is asymptotic, while [expanded order (1) and (3)](expanded_order.md) give explicit formulas from P, b and R.

The remaining obstruction to a better terminal rate can be stated precisely. Exponentially many descendants would require linearly many splits between expensive alternatives on a ray after the recorded low steps. The half-count argument excludes the limiting rate of one bit per two units, since the unrecorded price slack would be sublinear. At lower rates, the slack can be linear. Neither (4) nor the root-to-target argument supplies exact half density in this regime.
