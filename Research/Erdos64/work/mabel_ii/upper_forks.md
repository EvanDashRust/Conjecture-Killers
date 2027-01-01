# Physical order from the number of expensive forks

1 January 2027 UTC. Count the decisions on a ray at costs far above the logical scale, using [repeated reflections](repeated_reflections.md). The bounds concern **all physical sites**. We do not assume every slot satisfies a near-half count at its own maximum.

## 1. Result

Use M, K, R for the global opened logical circumference, maximum circuit sum of minima and maximum circuit sum of maxima in an ordinary derivation, or a family of them, strictly below N. Use floors of three as usual. Define
\[
             J=\log_2(2+R/K),\qquad \ell(x)=\log_2(2x),
 \quad \ell_2(x)=\log_2(2+\ell(x)),\quad
                 \ell_3(x)=\log_2(2+\ell_2(x)).
\]
For **each** root ordinary body Y,
\[
             \boxed{\quad \log_2(2+|Y|)=O(KJ\log(2+J)).\quad}              \tag{1}
\]
In the bivalent branch of the one-defect minimum, taking the family of its true ring blocks, this gives
\[
                 \log_2 N=O(KJ\log(2+J))
                           =O(M\ell_2(M)\ell_3(M)).                      \tag{2}
\]
The use of log in order expressions is ordinary logarithm, and the separate logical order bound is [side detours](side_detour.md#7-back-to-m). Here \(\ell_2,\ell_3\) represent iterated logarithms. In particular (2) is stronger asymptotically at the stated known upper price than exponentiating that price. No numerical N is obtained. The no-bivalent alternative and the order comparison to an unrestricted minimum are as in [transfer](transfer.md#2-conditional-conversion-at-a-genuine-first-failure).

## 2. Which decisions have to be counted?

In the decomposition at a raw of maximum p call a child large if its own maximum exceeds \(p/2\). There are at most two large children by [the terminal three-edge argument](slot_counts.md#4-layer-counts). The current root of the entire derivation can be handled separately. Every child anywhere has price at most R, since every slot lies on a real circuit and the children of a slot have simultaneous maxima there. Each node has \(2^{O(\sqrt{M\log(2M)})}\) logical sites by [the side count](side_detour.md#7-back-to-m) and at most twice that many slots by 2-degeneracy or the direct dipole bound. There are at most R children in a slot. We use \(K=O(M)\) from [minimum pricing](../astra63/cardinality_prices.md) and \(R\le K^{O(1)}\) with a polylogarithmic ratio from [smooth weights](smooth_slices.md).

Take any ray of proper nodes, stopping on the first price at most \(C_0 K\), for a sufficiently large fixed constant \(C_0\). A binary decision means descent to a large child when **two** large children exist. We show
\[
                   \#\{\text{binary decisions}\}=O(KJ\log(2+J)) .          \tag{3}
\]
Followed steps need not maximize. A plain step uses a single raw on a parallel alternative at the two lead edges. Other steps are nonplain.

Fix a dyadic band \(s\le p<2s\), with the choices made at \(p>C_0K\). For every step on the ray choose a true movement, the whole price outside the selected child conditional on using it. These choices are independently legal down the chain by [physical nesting](../astra63/general_pole_geometry.md#a-maximizing-descent), and their maxima are individually at most the successive drops of p. Write \(F_i\) for the sum of references before position i on the ray. On a plain step the reference is two. The F positions are distinct integers, with span at most \(2s\) for the band.

## 3. Nonplain decisions

In this band there are at most \(O(K)\) nonplain **steps** before exit. Partition the chain of nodes in the band into a bounded number of stretches with price drop at most \(s/16\), leaving at most a bounded number of isolated steps. For instance group nodes by bins of width \(s/16\), taking steps between bins separately. In a stretch with last child price at least s, every nonplain step has a movement pair differing by one or two by [the movement comparison](../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge), also for a nonmaximizing child. With more than a sufficiently large multiple of K steps, a sublist with common difference would give a progression of step one or two of diameter at least \(4C_1K+10\). The lower and upper shifts, including the fixed choices at all other steps of the stretch, lie between zero and \(s/16\). This uses actual drops even at choices with a much smaller movement than the drop.

The last raw has a price of each parity on every interval of length \(C_1K\) in its range by [unclipped windows](../astra63/unclipped_windows.md#1-scale-and-conclusion), with \(C_1\) fixed. Thus adding the progression covers every integer between its **lower** shift plus \(2C_1K+4\) and that lower shift plus s. For each target after subtracting the lower shift, take a price of suitable parity in the preceding \(C_1K+2\) integers. Close the first proper raw at its true exterior of minimum cost at most K. For large enough \(C_0\) the final interval has positive upper endpoint minus twice its lower endpoint. It gives a dyadic on a single physical cycle, impossible. This proves the bound for every stretch. Here a raw is proper because the root choice was set aside.

## 4. Plain decisions

For each binary decision with a plain step at i, the other large child lies in the opposing alternative. Its whole price set \(A_i\), including both leads and all other terms of that alternative, has maximum \(s/2<b_i<2s\). For \(i<j\) in the list
\[
                         A_i+A_j+F_j-F_i
\]
avoids dyadics. Indeed the first opposition closes the traversal that takes the two continuing leads at i, the fixed intervening movements and the opposition at j. Every independent pair is realized on this same cycle type. Neither the marker nor a second traversal at either parent is used. This is the exact [plain-step geometry](../astra63/plain_parity_images.md#1-data-and-claims); no parity correction is required.

Each menu has suffix loss \(O(K)\) by [signed half](signed_half.md#1-statement) and interval loss \(O(K\log^2(2+t/K))\) at length t by [moving loss](moving_loss.md#1-bound). Split the heights at s and subdivide the position interval into boundedly many windows at the lower endpoint of each height band. Apply [repeated reflections (1)](repeated_reflections.md#1-result), enlarging \(C_0\) first so its D lies below the lower endpoint of each band. This gives
\[
               O\big(K\log(2+\log(2+s/K))+\log(2+s/K)\big)
\]
positions. The second term is \(O(K)\) in this family. Summing this and §3 over \(O(J)\) bands gives (3).

## 5. A count of all the physical sites

To specify a visited node of the stopped tree, record the first child at the root separately. From a proper node reached this way the remaining depth is at most R. On the path to the specified node record the depth, and the positions and indices of the at most \(\log_2 R\) steps to a child of price at most half the parent. Use a fixed ordering of all children. The whole record has at most
\[
                        O(\sqrt{M\log(2M)}\log(2R)+\log^2(2R))=o(M)
\]
bits for growing M. Include an extra flag for the original root. On every remaining step the choice is forced or one bit at a binary decision. Thus (3) bounds the log of the number of visited nodes. No fair choice of a ray, or probability of surviving all previous decisions, is needed.

At a stopped node of maximum at most \(C_0K\) pay its entire physical order by [the elementary terminal bound](expanded_order.md#2-induction-on-the-longest-terminal-price), \(2^{O(K)}\). Unstopped nodes pay their own logical sites, including those with no children. If the original root has no children this suffices alone. All expansions are accounted for by this sum, with harmless overcounting at identifications. This proves (1). The [polynomial block count](expanded_order.md#4-a-computable-comparison-for-the-bivalent-ring-from-r) contributes only \(O(\log(2R))\) to the log of the order of the ring, giving (2). A family can have arbitrarily many unrelated roots, so (1) by itself is stated per root.

## 6. A smaller iterated logarithm in the physical price

There is also a gain in the bound feeding into J. We have
\[
                         R=O(K\ell(K)\sqrt{\ell_2(K)}\,\ell_3(K)).         \tag{4}
\]
In fact the [smooth weight argument](smooth_slices.md) improves in exactly the same way for D at a local raw or slot with the signed or width hypotheses there. We give the altered summation. For the width estimate use the same genuine segment with n plain sites and \(D=L+w+1\) in [smooth weights §1](smooth_slices.md#1-result-and-scales). Put \(j=\log_2(2+n/D)\) and \(H=\lfloor n/\sqrt j\rfloor\), taking \(n/D\) large. On any doubling class q of opposing caps above a fixed multiple of D and in any q-site window, [repeated reflections](repeated_reflections.md) gives
\[
                             O(D\log(2+j))
\]
origins. These are genuine opposing slots in the local derivation, so both interval estimates hold at D after absorbing constants. The additive j term is \(O(D)\) by the previous [price estimate](smooth_slices.md#1-result-and-scales). The earlier estimate is used first to avoid a circular bound.

Unserve caps of maximum above H. Dyadic summation gives an omitted count \(O((n/H)D\log(2+j))\) and sum of served maxima \(O(nD j\log(2+j))\). Thus in the two smooth tests of [§§2–3 there](smooth_slices.md#2-the-weighted-bound) the new error is
\[
             O\left(D+(n/H)D\log(2+j)+(H/n)D j\log(2+j)\right)
                    =O(D\sqrt j\log(2+j)).
\]
The same cap shift is allowed since the omitted count is \(o(H)\). The odd-extra multiplicity now gives \(n=O(D\sqrt j\log(2+j)\log(2n))\). The preceding price estimate implies \(\log(2n)=O(\ell(D))\), \(j=O(\ell_2(D))\). Apply the same full-branch and signed-clipping passages as in the cited proof. This proves (4). The odd-extra multiplicity remains logarithmic and we have not proved \(R=O(K)\).
