# Two macroscopic prices and an odd step force strictly ordered chains of powers

31 December 2026 UTC. This is a further test beyond [near-full sums](uniform_windows.md). It uses a fixed odd difference on an actual third term, possibly just one. The new test concerns the **individual** dyadic witnesses in each of the other two branches. No fixed profile or ratio of their heights is assumed.

## 1. The obstruction

Let A and B be genuine ordinary raw or whole nonbare serial menus strictly below the one-defect minimum N. Let p,q be their respective maxima, \(L_A,L_B\) their own largest opened logical circumferences increased to three, w any common upper bound on their consecutive interval widths. Set \(T=\min(p,q)\). Suppose
\[
              L_A+L_B+w=o(T),\qquad
              w(A+B+\{0,d\})=o(T)                              \tag{1}
\]
where \(d>0\) is any fixed odd integer and \(w(U)\) denotes the greatest consecutive interval width of U. For a physical application, require all these sums up to translation on one actual template, with both positions and the step usable independently. This applies for instance to two macroscopic slots and another nonbare slot on a terminal path of the [lowest large opening](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure), with \(d=1\). An additive price overlap on two different routes would not suffice.

In **each** menu there is a maximizing descent segment with \(n=\Theta(p)\) plain steps for A, and \(n=\Theta(q)\) for B. Use [the reference coordinate](plain_parity_images.md) with one origin \(x_i\) per plain step. Between origins the cost is at least two per plain advance. All but \(o(n)\) of the sites carry an actual opposing cap with an even power \(P_i\ge4\), \(P_i=o(n)\) uniformly. The parity blocks I of consecutive sites separated by the forced odd moves have coordinate lengths \(L_I\), counted inclusively.

* Pair the integers into cells \(\{2a,2a+1\}\). At all but \(o(n)\) sites, both \(x_i+P_i\) and \(x_i-P_i\) are paired within their cells to another image of the **same sign** from a different origin. One partner has strictly larger power and one strictly smaller power.
* For each fixed k, at all but \(o(n)\) sites one can follow the partner of smaller power k times and also the partner of larger power k times. Signs of the links alternate. So do the coordinate parities of the origins. The powers change by a factor at least two at every link. Each individual link uses a single pairing of cells. There is no copying of any cap.
* All but \(o(n)\) origins satisfy
\[
                  L_I=o(P_i)                                  \tag{2}
\]
  uniformly after a diagonal choice. Moreover the density of sites with \(P_i=P\) in any window of length P is vanishing, uniformly over P, after \(o(n)\) deletions. This holds for a dyadic P chosen after the window is seen. At most \(o(n)\) sites in total have any one common P even without the window restriction.
* In particular the elementary periodic construction with a bounded number of primary powers cannot exhibit (1). This does not exclude a sequence of longer and longer chains.

## 2. A menu and its neighbor almost agree

Assume \(p\le q\), and call \(A^*=A\cup(A+d)\), \(B^*=B\cup(B+d)\). On \([0,p]\), [uniform windows](uniform_windows.md#1-results) gives at least \(p/2-o(p)\) entries of A. Choose a missing position t of the sum in (1) in \([0,p]\) with \(p-t=o(p)\). Such a position exists by the width hypothesis. In \([0,t]\) the sets \(A^*\) and \(t-B\) are disjoint. The latter has at least \(t/2-o(t)\) entries by the same windows bound. Hence
\[
               |A|=p/2+o(p),\qquad |A\triangle(A+d)|=o(p).    \tag{3}
\]
For B partition its range into intervals of length between \(p/3\) and p, ignoring integer rounding. For each \([a,a+h]\) take a missing \(t\le a+h\) with \(a+h-t=o(p)\). On \([a,t]\), \(B^*\) is disjoint from \(t-A\), giving the same estimate on this interval. Both errors are uniform by (1) and the window bounds. Sum over pieces, allowing the fixed d extra endpoint entries. This gives (3) for B with q in place of p. In fact either unshifted menu has half density up to \(o(1)\) on **every** interval of length comparable with T in its range, by the same calculation on shorter intervals and bounded subdivision.

## 3. Finding the two maps

Work in A, with identical reasoning in B at its own maximum. Use the [width expansion](width_absolute_half.md#2-expansion-at-the-actual-width) throughout one maximizing tree. There are boundedly many unary chains, all plain steps together pay \(p-O(L_A+w)\) of the price, and the total contribution of every other step and small frontier term is \(O(L_A+w)\). Thus one unary chain has \(n=\Theta(p)\) plain steps. Trim at its first and last plain steps. Along this segment use the even price when available at a nonplain step. When forced odd use the larger of a pair differing by two. The sum of the maximum costs of all interruptions in the segment is \(o(n)\), by that same expansion. Every reference price through a chosen cap at one of these levels lifts into A with a common translation of the whole coordinate frame.

Except at \(o(n)\) plain sites, all opposing maxima are at most \(H=o(n)\). Indeed for each fixed \(c>0\) an opposing cap with maximum in \([cp,p]\) has at least half that maximum minus \(o(p)\) distinct entries by [absolute half density](width_absolute_half.md), since its own width is at most w and its logical scale at most \(L_A\). This is a through menu with its two leads included. The [one-scale reflection test](no_raw_prices.md#4-local-quantitative-three-reflections) as in [the maximizing descent argument](half_linear_prices.md#4-a-chain-with-many-plain-steps) gives only \(o(p)\) such sites on the bounded number of doubling ranges and position intervals. Take the cutoff to zero slowly. A unit cap needs no such estimate.

Thus all assumptions of [the two-image calculation](plain_parity_images.md#1-data-and-claims) hold, including simultaneous reductions by two across forced odd interruptions. In particular \(\max L_I=o(n)\). Discard the \(o(n)\) unserved and unit sites and choose one even power \(P_i\) in each remaining cap. Let
\[
                   F=\{x_i+P_i\},\qquad G=\{x_i-P_i\}.
\]
Each map is injective. For example an equal plus image at different sites gives a dyadic at twice the larger power on a physical pair. Both sets have size \(n-o(n)\) and lie in an interval of length \(2n+o(n)\). Choose a power \(S=o(n)\) greater than \(10(H+\max L_I+1)\). F is disjoint from each of
\[
                         G+S,\qquad G+2S,\qquad G+S+2 .
\]
For the last set a collision gives a pair of reference cost \(S+2\), with separation greater than every block span, and one reduction gives S. For the first two the unmodified pair already gives the power.

These three translates are therefore the same set up to \(o(n)\) entries. Translation by \(-S\) on the comparison of the first two gives the near partition by F and G **without** translation. The last comparison gives \(|G\triangle(G+2)|=o(n)\), hence also \(|F\triangle(F+2)|=o(n)\). Moreover F lies in a translate of A. In the framing interval of length \(2n+o(n)\), this translate differs there from F by only \(o(n)\) entries. Indeed outside the frame the remaining portion of the menu's range in \([0,p]\) has length at least \(p-2n-o(n)\) and consists of at most two intervals. On each of length comparable with p use [the lower window bound](uniform_windows.md), and drop any of length \(o(p)\), passing to subsequences if needed. Equation (3) gives the upper estimate inside. Using its shift conclusion gives \(|F\triangle(F+d)|=o(n)\). Since d is a fixed odd number, composing these translations with a fixed number of shifts by two gives
\[
                   |F\triangle(F+1)|+|G\triangle(G+1)|=o(n).
                                                                  \tag{4}
\]

## 4. Two neighbors and the forbidden maximum

In the paired cells of §1, (4) matches all but \(o(n)\) plus images in pairs and likewise all but \(o(n)\) minus images. Each pair of origins has opposite coordinate parities since powers are even. Its powers are different, since different origins have separation at least two. Both partners of a site cannot be the same other site, since equalities in both cells with the same offset would force their powers equal.

Now let \(u,v\) be the partners of i at the plus and minus ends. The mate in **both** cells is displaced by the same \(\sigma\in\{1,-1\}\), determined by the parity of \(x_i\). Thus
\[
               x_u=x_i+P_i-P_u+\sigma,\qquad
               x_v=x_i-P_i+P_v+\sigma.
\]
If both neighbors have smaller power then \(x_u>x_v\) and
\[
                   x_u-x_v+P_u+P_v=2P_i .
\]
The opposing caps at v and u with the actual reference movements between them give this dyadic. Hence no site with both neighbors can be a strict maximum.

The link graph has degree at most two. Direct each edge toward the larger power. Each site has at most one incoming edge by the maximum test. There are \(n-o(n)\) edges, so just \(o(n)\) sites have no incoming edge. Except at these and the sites missing a link, every site has exactly one larger and one smaller neighbor. Removing the fixed-distance k neighborhood of the exceptions costs \(o_k(n)\) sites. This proves both chain assertions.

## 5. Paying a whole chain against one interval

Use sites with both chains of length k away from the exceptional vertices of §4. In any downward chain the successive coordinate distances are bounded by \(P_i-P_j+1\) for a downward link from i to j. The sum over the chain is at most \(P_{\rm start}+k\le 2P_{\rm start}\), since a starting power supporting k halvings is at least \(4\cdot 2^k\). A list of the first \(k+1\) sites from every starting site of **one common power** P has no repetitions anywhere. Indeed every vertex used has a unique upward route for the portion in question, and no power occurs twice on it. Thus a window of length P has at most \((5P+1)/(k+1)\) such starts. The global count is at most \(n/(k+1)\). Take k increasing to infinity sufficiently slowly.

For (2) take any fixed C and \(0<\alpha<1/4\). In each original block I ignore all sites at distance below \(\alpha L_I\) from either extreme. This loses \(O(\alpha n)+o(n)\) since the block count is \(o(n)\). From the remaining starts of power at most \(CL_I\), pay their first \(k+1\) downward sites to the block. All paid sites are within \(2CL_I\) of the block. Each such start has power at least \(\alpha L_I-1\), since its smaller neighbor is in a different coordinate parity, hence outside the block. For bounded \(L_I<2/\alpha\) drop the entire block at total loss \(o_\alpha(n)\). Any one paid site can be reached from at most
\[
                          2+\max(0,\log_2(2C/\alpha))
\]
such starts **in the fixed block**, since they all lie on its unique upward chain and their powers are in \([\alpha L_I/2,CL_I]\). Hence there are \(O_{\alpha,C}(L_I/(k+1))\) such starts in the block. Sum over the original blocks, let k tend to infinity, then let \(\alpha\) decrease to zero. Apply this at each fixed C to get (2).

In particular by [block entropy](plain_block_entropy.md), with any prescribed small fixed loss we have \(P_i\gg L_I\ge n^\eta\) for a fixed \(\eta>0\) depending on that loss, where the first ratio diverges. The [odd cap price](plain_parity_images.md#2-nearly-full-images) may at the same time be only \(Q_i+1\) with \(Q_i=o(L_I)\). This sharpens the scale separation. It has not contradicted it.

The [finite controls](check_power_chains.py) and [receipt](check_power_chains.txt) test the orientation, equal-offset identity and packing claims. A separate [periodic comparison](periodic_primary.md) tests what happens without the unit displacement. These computations do not verify the upstream half-density or graph estimates.
