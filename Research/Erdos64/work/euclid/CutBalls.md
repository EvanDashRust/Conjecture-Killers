# A bound on growth away from a cut and a strict distance coefficient

2 January 2027 UTC. These conditional statements apply to the original graph before any identifications. All logarithms in the stated exponents are binary.

## 1. Results

Let X be simple, dyadic-free, of order \(n\le2N\), and let S be nonempty of size s covering all sites of degree below three. Use \(L\ge3\) as a bound on every simple path off S. Denote by \(B_r(S)\) all sites at X-distance through r from S, including S. Under the assumptions of [OrdinaryVolume](OrdinaryVolume.md) alone,
\[
                         |B_r(S)|\le s\,2^{r+o(\sqrt L)}           \tag{1}
\]
for all integers \(r\ge0\), uniformly. In particular a high degree or a large number of ordinary sites adjacent to an arbitrary set of lost stars cannot cost a positive fraction of the squared-logarithm exponent.

With the inputs of [TwoBranchLength](TwoBranchLength.md) and §3 below, for every fixed \(\alpha>0\) there is \(\beta_\alpha>0\) such that, for large L,
\[
   \boxed{\quad r\ge\alpha\sqrt L\quad\Longrightarrow\quad
                       |B_r(S)|\le s\,2^{(1-\beta_\alpha)r}.\quad}       \tag{2}
\]
The coefficient is not evaluated. We keep the dependence on \(\alpha\).

For a connected X with \(n^{o(1)}\) initial low sites and global longest simple path length \(L\le C\log_2^2 n\) at fixed C, (1) implies \(\Delta X=n^{o(1)}\). Under (2) there is a fixed \(\zeta>0\) for which

* every center has eccentricity at least \((1+\zeta)\log_2 n\),
* all but \(n^{2-\zeta}\) unordered pairs have X-distance at least \((2+\zeta)\log_2 n\).

The last two inequalities are on **shortest** distances. [TypicalPairs](TypicalPairs.md) gives the separate statement on intervals of actual prices. Both typical-pair estimates may be imposed by a union bound.

## 2. Nesting is a lower bound on every access length

Use the target-weighted bound [TypicalPairs §2 (3)](TypicalPairs.md#2-select-targets-by-their-actual-sites) for \(T=B_r(S)-S\). That section's elementary weighting only uses OrdinaryVolume. In any eligible Y, assign each T site to one occurrence at which it is a skeleton site, as there. The two terminals of every parent are absent from every immediate raw child by [TwoBranchLength §2](TwoBranchLength.md#2-two-large-child-occurrences-on-the-same-path), using the genuine lead at a bivalent end. All child open stars are still full X stars. Consequently a target assigned at depth h, counting Y at depth zero, has X-distance at least h from S. Indeed a path to the target from S has to hit the two-terminal set of every successive occurrence. These sets are disjoint along the chain. A path starting at a root terminal still pays the h transitions. Detours outside the body cannot avoid these cuts.

Use the code with binary choices on moves above half price, recording the indices of all other moves as in SquareLog §3. The body can include S only at its two poles, so all its free paths are through \(3L+4\). The total index and depth cost is \(o(\sqrt L)\) by [OrdinaryVolume (4)](OrdinaryVolume.md#3-a-logical-graph-in-a-3-connected-completion) and geometric summation down the half drops. The individual logical order costs \(o(\sqrt L)\) further bits. At depth through r there are at most r binary instructions. This bounds the number of assigned targets by \(2^{r+o(\sqrt L)}\). Apply the weighted estimate and include S, proving (1).

## 3. What may interrupt a priced line

For the improvement use these additional ordinary inputs at [Astra 4f1a319211d98f46e67c367a7af6d2ab3ade29e9](https://github.com/EvanDashRust/Conjecture-Killers/tree/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63), with their stated qualifications.

* At an arbitrary move into a selected raw child, let U be the full menu of costs **outside** the child, on parent templates using it. For a nonplain move, \(\max U\le C_0(|U|-1)\), and absence of a unit bounds \(\max U\) absolutely. This is the [arbitrary-child calculation](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/logical_mark_pass.md#a-bounded-number-of-compatible-expensive-encounters-on-any-short-descent) using ordinary_two_tracks. The maximum here can be **smaller** than the price drop.
* Use [uneven_sumsets (1)](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/uneven_sumsets.md#an-uneven-sumset-test) on movements with a unit and [linear_consecutive](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_consecutive.md) at width eight. Thus a raw of large terminal maximum p supplies at least \(c_*p\) starts y of \([y,y+8]\).

Suppose (2) fails along a sequence, with \(|B_r(S)|\ge s\,2^{r-o(r)}\), \(r\ge\alpha\sqrt L\). We have \(r=O(\sqrt L)\) by RelativeSquareLog. Choose one eligible Y with \(2^{r-o(r)}\) assigned sites by §2. Code their records by the fixed-ratio bands of TwoBranchLength §3, using ratio 1.05 throughout. The log cost outside the choice bits is \(o(r)\). Fix the stop depth, exit instructions and length of the bit string so there are \(2^{r-o(r)}\) different strings remaining. Its length must be \(r-o(r)\), since the depth is through r. Each such record therefore uses just \(o(r)\) steps other than paid plain decisions, by the nonplain paid bound and the depth.

Number the paid plain decisions on any of these lines. From ranks \(\lceil r/4\rceil\) through \(\lfloor 3r/4\rfloor\) all their parent prices are \(\asymp_\alpha r\). The upper bound follows from the summed charge \(1.05(3L+4)\) and monotonicity. The lower bound follows from the remaining strict decreases by two. Hence in one band \([q,1.05q]\), \(q\asymp_\alpha r\), we have at least \(\theta_\alpha r\) such decisions. They lie on one segment of the line, with all intermediate prices in that band. Use the first such fork to close the chosen direction through the opposite one at price through \(0.1q+o(q)\), exactly as in TwoBranchLength §3. Work from its selected child down to and including the last paid decision of the segment. All the outside maxima of the movements here sum to at most \(0.05q\). Let the final child be Z.

Fix a small \(\tau>0\). Among the intervening nonplain steps with \(\max U\le\tau r\), those with no unit contribute \(o(r)\) in total by the absolute bound. For the others put
\[
          W=\sum(\max U-\min U),\qquad
          K=\sum(|U|-1).
\]
When nonempty, \(K\le W\le C_0 K\). Translate each menu to zero. The sumset input gives all integers from \(12\tau r W/K\) through \(W-12\tau r W/K\), with integer rounding. These choices lift independently through the same chain. If \(W>24C_0\tau r+\Omega(r)\), fix the other movements and use the initial closure. This supplies a cycle completion interval of width \(\Omega(r)\) at upper cost through \(0.15q+o(q)\). Its subtraction from a dyadic in \([0.4q,0.8q]\) is inside \([1,q]\) and meets the menu of Z by its vanishing gaps, impossible. Therefore the **whole sum of movement maxima** at these small nonplain steps is at most
\[
                            24C_0^2\tau r+o(r).                 \tag{3}
\]
This includes an empty list. The bound holds uniformly after fixing \(\tau\). It does not estimate the minimum at a single macroscopic interruption.

## 4. Choose a good piece without requiring that every jump be small

Fix a small \(\xi>0\) in terms of \(c_*\) alone. Then choose \(\tau\) so the right side of (3) is below \(\xi\theta_\alpha r/8\) for large r. Unpaid plain steps add only \(o(r)\), since each advances by two. Cut the segment at every nonplain movement with maximum above \(\tau r\), at most \(O_\alpha(1/\tau)\) steps by the total maximum bound. The pieces together still have at least \(\theta_\alpha r/2\) paid plain decisions. Discard pieces where the sum of reference advances at steps other than paid plain ones exceeds \(\xi\) times their number of paid plain decisions. Here use the same fixed template per edge for every record as in TwoBranchLength. The discarded pieces account for at most half of the remaining paid decisions. Thus one piece has \(m\gtrsim_{\alpha,\tau}r\) paid plain decisions and other reference cost at most \(\xi m\). Trim it to start and end with such decisions.

Write B for total reference advance in this piece. Thus \(2m\le B\le(2+\xi)m\). Its final raw has maximum \(p\ge q\), while \(B\le0.05q\). Use the reflection argument of [Astra binary_midpoints §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/binary_midpoints.md#5-ending-the-tree), with the following quantitative allowance for the omitted steps.

Partition \([1,p]\) into intervals of width at most \(B/10\), using at most \(12p/B\) intervals for large B. Some interval \([u,u+B/10]\) has at least \(c_*B/12\) run starts y. Let D be the least power at least \(u+B\). Choose a final raw price x within \(o(B)\) of \(\max(0,D-u-2B)\) by the gap input. The target is at most u, and \(p=O_{\alpha,\tau}(B)\). We have
\[
                       B-o(B)\le D-u-x\le2B+o(B).
\]
For every such y the window \(D-x-y-8\le2l\le D-x-y\) lies within \(1\le l\le B\) except for \(o(B)\) starts near the lower edge u. The backward distances to the paid plain steps have spacing two outside the other reference intervals of total length at most \(\xi m\). Discard windows within distance four of either endpoint of the piece or of any such other interval. This loses at most \(100(\xi m+1)\) starts, since each unit of length sweeps two values of y and there are at most \(\xi m\) other steps of positive length. Choose \(\xi<c_*/10^5\) initially. At least \(c_*B/24\) starts remain for large B. Each window contains a paid plain distance l, and any one l can serve at most nine starts.

At all these distinct earlier decisions the same translated x is forced. Otherwise use that price in the other child and the indicated \(D-x-2l\) in the chosen branch at that step, in coordinates of the final raw. Their true cycle price would be D. Hence some global price must survive \(\Omega_\alpha(r)\) forced choices on a prefix. All constants including the cost of removing large movements were fixed before r grew. The fair-bit bound of TwoBranchLength §5 now excludes \(2^{r-o(r)}\) strings of length at most r. There are only \(3L+4\) possible global prices. This proves (2).

The point of the two tolerances is that a single large jump can be left unrestricted. A summable collection of jumps may even have positions dense in a limiting axis. We first bound the **total** of the small ones and then select a piece of low relative interruption cost. The density of run starts per unit B in §4 has no factor tending to zero with the selected relative length of the piece.

## 5. Degree, radius and typical distances

At \(L=O(\log_2^2 n)\) apply (1) at radius one with all low sites and any prescribed center. This gives \(\Delta X=n^{o(1)}\), uniformly over centers. For the stronger conclusions fix \(\alpha<1/\sqrt{C+1}\) and take \(r=\lceil(1+\epsilon)\log_2 n\rceil\) with \(\epsilon>0\) small enough that \((1-\beta_\alpha)(1+\epsilon)<1-\beta_\alpha/2\). By (2) the ball at every center still misses all but a polynomially small fraction of n.

Take the cut of [TypicalPairs §6](TypicalPairs.md#6-almost-every-pair-in-one-graph) with \(0<\gamma<\beta_\alpha/8\). Its r-neighborhood has at most \(n^{1-\beta_\alpha/4}\) sites for large n. Apart from \(n^{2-\zeta}\) pairs for some sufficiently small \(\zeta>0\), the two vertices lie outside that neighborhood in distinct components of the cut complement. Each path between them must pay both distances to the cut, so their distance is greater than \(2r\). Decrease \(\zeta\) to also satisfy the displayed coefficients in §1. Neither estimate proves a superlogarithmic distance at unrestricted order.
