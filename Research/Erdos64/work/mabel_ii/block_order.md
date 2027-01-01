# The order of occupied positions across odd changes

1 January 2027 UTC. A finite refinement of [the parity images](../astra63/plain_parity_images.md). The two signs have a bounded number of changes even when the primary occupied set has many different source blocks. We use alternating reference prices at the odd interruptions. This estimate alone does not give a linear bound on the true maximum price.

## 1. An ordered pair of images

Use a list of plain choices separated by interruptions. Each plain advance costs two, and the opposing menu at served position i has an even power \(P_i\in[4,H]\). Take fixed even prices wherever possible at an interruption. At every other interruption take an odd pair differing by two, and in order choose the higher, lower, higher, lower and so on. All choices at intervening interruptions can be changed independently on the one true cycle through two opposing menus. This is the [physical chain rule](../astra63/half_linear_prices.md#1-results). For the numerical theorem it suffices to require that every such sum misses all powers of two at least four.

Write \(x_i\) for cumulative price up to i, excluding the advance there, and \(b(i)\) for the number of odd interruptions strictly before i. These numbers label the blocks. In passing from i to j with \(i<j\), at least \(\lfloor(b(j)-b(i))/2\rfloor\) of the odd choices permit increasing by two and at least that many permit decreasing by two. In particular if the two coordinates have the same parity, the total may be changed by **every even integer of magnitude at most \(b(j)-b(i)\)**. Neither earlier nor later sites outside the two oppositions are used.

Take a dyadic \(S>2H\) and use
\[
                     p_i=x_i+P_i,\qquad m_i=x_i+S-P_i .
\]
Tag each entry y with its sign and its block \(b(y)=b(i)\). The entries are all different. Within either sign a coincidence would give twice the larger power. A mixed coincidence gives S. At one site \(p_i<m_i\).

For **every two entries of the same parity** with \(b(y)\ne b(z)\), we claim
\[
                               |y-z|>|b(y)-b(z)| .               \tag{1}
\]
Indeed the origin coordinates have the same parity. Suppose the inequality fails and put their origins in increasing order. Changing the intervening prices by an allowed even amount can make the later image equal to the earlier one, since only their difference matters. All true movement prices remain positive. Within a sign the pair of actual prices now closes to twice the larger power, and across signs the only possible new equality puts the plus site later, giving S. This proves (1). It is essential here to allow a choice of corrections specific to the tested pair.

In particular if two occupied entries of the same parity are two apart they have the same block, since unequal blocks at those entries differ by at least two. **Every uninterrupted run on either parity lattice comes from just one block.** In any integer interval let Z count the unoccupied sites and sum changes of the block numbers between consecutive occupied sites of the respective parity, separately on the two parity lattices. Then
\[
                        \sum |\Delta b|\ \le\ 2Z .              \tag{2}
\]
Indeed a gap of size \(2r\) has \(r-1\) missing positions and the block change is an even integer strictly less than \(2r\) whenever nonzero. The argument charges no boundary term.

## 2. Changes of sign

Suppose each block lies in an interval of diameter at most L and the displacement between consecutive **whole** blocks, including the end-to-next-start step, is at most B. Equivalently we may just assume
\[
                    |x_i-x_j|\le L+B|b(i)-b(j)|
\]
for all recorded i,j, increasing B if necessary. In particular bounded odd increments and blocks of length at most L give \(B=O(L+1)\), even with unserved places, if L bounds all stretches from one odd interruption to the next. Let \(S\ge4(2H+L+1)\). On any test interval, the number of changes of sign in the two lists of occupied positions of each parity is at most
\[
                              C(B+1) Z/S                         \tag{3}
\]
for an absolute C.

Indeed if a sign change has coordinate gap at most \(S/4\), its two origins have distance at least \(3S/4-2H\), so their block difference multiplied by B is at least \(S/2\). Sum by (2). A larger gap uses at least \(S/8-1\) empty positions and these gaps are disjoint on their own lattice. This proves (3), also if the original list has arbitrary extra holes. There is no upper bound on the number of colors of even powers.

## 3. Variation under a smooth test

In the setting of [smooth weights](smooth_slices.md#2-the-weighted-bound), write n for the number of plain sites, R for the number left unserved **including** unit caps, D for an upper bound on the total maximum advance at interruptions plus one, and \(S=o(n)\) as in §2. Assume \(H\) bounds all retained maxima. The alternation changes neither the width of the full coordinate frame \(2n+O(D)\) nor the discrepancy \(O(D)\) of the full list from half the integer sites. For the inner interval \([n/2,3n/2]\) the number of holes in the two primary images is at most
\[
                        O\left(D+R+\frac{S}{n^2}\sum P_i\right).   \tag{4}
\]
For clarity, use a nonnegative weight f supported inside \([n/4,7n/4]\), at most one, equal to one on the inner interval, with Lipschitz derivative of constant \(O(1/n^2)\) and slope \(O(1/n)\). The sum over all plain sites of \(f(x_i)+f(x_i+S)\) agrees with the full integer weight up to \(O(D)\) by summation by parts. Drop the R sites. On each remaining site moving to its two actual images costs \(O(SP_i/n^2)\) by the mean value estimate on the opposite derivatives as in the cited proof. This proves (4).

Combining (3) and (4), both sign words, in order on their respective parity lattices **after omitting holes**, have together at most
\[
               O\left((B+1)
                    \left(\frac{D+R}{S}+\frac{\sum P_i}{n^2}\right)\right)
\]
changes on that interval. This uses the total first moment only for the second term. Treating the positive and negative images separately would not give that cancellation.

For example in the [unbounded-ratio segment](../astra63/half_linear_prices.md#5-a-single-nearly-uninterrupted-segment) take a uniform bound H tending to infinity with \(H=o(n)\) after setting aside \(o(n)\) caps. There are \(o(n)\) unit sites by the [extra unit image](../astra63/plain_parity_images.md#2-nearly-full-images) with the earlier all-high reference. That count refers to the **actual sites**, so they can now be set aside when changing to the alternating reference. Every block still has span \(O(H+D+R)=o(n)\) by the aligned bound. Choose \(L,B=O(H+D+R)\) covering all stretches and a power S growing faster than \(H+D+R\) but still \(o(n)\). Then the number of sign changes in the inner interval is \(o(H+D+R)\). The failure to control all **odd** prices on a block remains. In particular this does not presume a bounded multiplicity of the odd images in the [checksum examples](../astra63/checksum_alignment.md).

[Checks](check_block_order.py) and [receipt](check_block_order.txt) enumerate corrections and price choices on small interrupted lists. They also test [the sparse midpoint inequality](sparse_midpoints.md#1-a-finite-estimate-with-a-per-entry-exception-count) and a rational lower bound on its recurrence factor.
