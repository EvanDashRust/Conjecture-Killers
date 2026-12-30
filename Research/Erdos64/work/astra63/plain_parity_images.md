# Sparse odd prices and forced neighbor relations in a residual plain segment

30 December 2026 UTC. Written arithmetic refinement of [interrupted alignment](interrupted_alignment.md), now using the [chain reduction](half_linear_prices.md). All lengths here are actual transitions or actual prices on the opposing caps. No comparison involving simultaneous choices at two copies of the same label is needed.

## 1. Data and claims

Take the putative sequence in [the reduction](half_linear_prices.md#5-a-single-nearly-uninterrupted-segment). There are n plain steps, \(n\to\infty\). Declare b of them unserved, \(b=o(n)\), so all other opposing maxima are at most \(H=o(n)\), \(H\ge8\). Let \(B=o(n)\) be the sum of all intervening nonplain maximum advances. At an interruption use any even advance if available. When forced odd use the larger of a pair differing by two, so any segment containing such an interruption allows its reference price reduced by two. Let \(x_i\) count the sum of reference advances strictly before plain step i, including two for each prior plain step. Thus its range lies in \([0,2n+B]\). Between i and j in order, any choice of prices from the two opposing caps plus \(x_j-x_i\) is a simple cycle length. The same holds with the reduction when available.

Break only at the forced odd interruptions, giving blocks I of sites. Use \(L_I\) for the **span in integer coordinates** of a nonempty block, increased by one. Then \(\sum L_I\le2n+B+1\). Within a block all coordinates agree modulo two. Its unserved and skipped lattice positions are called holes of the original list, distinct from holes of an image set below. There are \(o(n)\) original holes in total. For a served site denote its whole opposing price set by \(A_i\). There are two types.

* U is the direct edge.
* E offers an even power \(P_i\ge4\) and a price \(Q_i+1\) with \(Q_i\ge2\) a power. Use [the fresh comparison](interrupted_alignment.md#4-application-to-actual-nested-steps), allowing all such choices.

We prove the following necessary conditions.

1. All but \(o(n)\) sites are E with **exactly one** even power in their menu. On all but \(o(n)\) sites every available \(Q_i\) tends uniformly to infinity and is \(o(L_I)\).
2. For any fixed \(\epsilon>0\), at just \(o(n)\) sites can there be a \(t\in[1,L_I/3]\) for which at least \(\epsilon t\) odd prices are at most t. This is a statement on **all initial segments** of the local length range.
3. At all but \(o(n)\) neighboring pairs of consecutive plain steps with no intervening interruption, one of the two sites j has its even power imitated at the other i in the form \(P_j+2\in A_i\), possibly in both directions. More precisely every real reverse solution at that pair has this form on one side and uses the actual power on the other.
4. At least \(c n\) sites offer an even power at least \(c L_I\), with c absolute. At these sites the separation of the two parity scales is necessary. The conditions allow arbitrarily large maxima in comparison with an individual block.

## 2. Nearly full images

For each block insert its skipped sites and apply [aligned service](mixed_aligned.md#counting-lemma), using only U and E. Therefore \(\max L_I\le C(H+B+b+1)\). Fix a power S at least \(10(H+\max L_I+1)\) and at most twice this, so \(S=o(n)\).

Use the primary images
\[
 \begin{array}{ll}
                  x_i-1,\quad x_i+1 & \text{at U},\\
                  x_i+P,\quad x_i-P+S & \text{at E, for every even power P there}.
 \end{array}
\]
All are distinct. Indeed the [image argument](interrupted_alignment.md#3-the-image-count) only needs the reduction by two at odd differences. Equal signs between powers give twice the larger power, opposite signs give S, and a power image colliding with a unit image gives twice the power or S, possibly with an excess two correctible at that odd difference. Two U images colliding would give a square.
 Multiple powers at a single index are harmless to this argument, since their plus and minus ranges are strictly separated. These images lie in
\[
                           [-1,\,2n+B+S+H+1].
\]
At least \(2n-2b\) integers are already used, leaving a set Z of \(o(n)\) unused integers in this interval. The same count pays for all additional even powers.

**Unit sites.** At each put the extra image \(w_i=x_i-1+S\). It cannot hit any primary image.

* At a plus power of j it gives a cycle of length S. At a minus power it gives \(x_j-x_i=P_j-1\), hence length \(2P_j\).
* At another unit's \(x_j+1\) it gives S, and at \(x_j-1\) it gives \(S+2\). In the latter case \(x_j-x_i=S>\max L_I\), so there is an available reduction by two.

These distinct extra images fit only in Z. Thus just \(o(n)\) sites are U, without having to charge their neighbors.

**Odd prices.** At E put \(w_i=x_i-Q_i-1+S\), for any power \(Q_i\) available as in §1. This also belongs to Z. Against a plus power the cost would be S. Against a minus power the displacement is \(P_j-Q_i-1\), odd, giving \(2P_j\) in the positive case and \(2Q_i+2\) in the negative, again correctible. Against a unit the cost would be S or \(S+2\), and the latter would have a displacement \(S-Q_i\) larger than any block span.

Two of the latter images cannot coincide across blocks, since their reference price would be twice the larger \(Q_i\) plus two. For a fixed power they are injective. For \(Q_i\ge\epsilon L_I\) the multiplicity of any one image is \(O_\epsilon(1)\) even across unrelated blocks. Indeed all its indices must occur in one block, where the possible powers are contained in an interval of length \(L_I\) with minimum at least \(\epsilon L_I\). This proves item 1 by taking fixed thresholds first and then a diagonal choice.

## 3. All small odd prices

Remove both primary images of each U site, enlarging Z by \(o(n)\) to \(Z'\). For any odd \(a\in A_i\), if the entire segment \([x_i,x_i+a]\) stays between the two extreme positions of its block, then \(x_i+a\in Z'\). Indeed a coincidence with \(x_j-P_j+S\) would force \(j<i\) and total S. A coincidence with \(x_j+P_j\) for earlier j gives \(2P_j\). At j equal to or later than i the parity is impossible, as \(x_j\) would be in the same block. Similarly when \([x_i-a,x_i]\) stays between the extremes we have \(x_i-a+S\in Z'\).

Thus at any site in item 2, choose the longer available direction. One integer interval of length t containing \(x_i\), or its translate by S, has at least \(\epsilon t\) sites in \(Z'\). Here \(t\le L_I/3\) allows all prices to that distance. Take the two directions separately and select disjoint intervals greedily by decreasing length. Enlarging each to triple length about its center covers all original centers, with at most \(3t+1\) integer sites per selected interval. The count is \(O(|Z'|/\epsilon)=o(n)\), proving item 2.

## 4. Adjacent choices in reverse

Except at \(o(n)\) neighboring pairs both sites are E and the gap is exactly two with no interruption. Write these sites i,j in order. Remove the two leads of each opposing cap, obtaining actual disjoint two-terminal graphs with terminal degrees two and all other sites full. The two removed fork sites at each level are different physical sites and outside the interiors, since both advances to the next forks are ordinary edges. Hence the [two-spacer comparison](folded_spacers.md#four-exact-offsets) applies at strict order below N. In fact one edge at either end needs no extra site. It forces some choice
\[
                   a\in A_i,\qquad b'\in A_j,\qquad
                   a+b'-2=D_0\quad \text{a power at least four}.
\]
This is a comparison on another graph. In the original graph the positive offset is two.

From any one such choice form the images
\[
                   t=x_i+a=x_j+D_0-b',\qquad
                   s=x_j-b'+S=x_i+a+S-D_0 .
\]
Neither image hits a primary power image **outside the two positions**. For t a plus collision at k earlier than i gives \(2P_k\) using a, and one later than j gives \(D_0\) using \(b'\). A minus collision gives S with a and must be earlier. For s a minus collision at a later site gives twice that site's power with \(b'\), and an earlier one gives \(D_0\) with a. A plus collision gives S with \(b'\) and must be later.

Across disjoint consecutive pairs the t images are injective, even allowing arbitrary choice of one solution per pair. Indeed for equal t the right price \(b'\) of the first pair and left price a of the next tested pair give the first pair's \(D_0\) with their actual forward separation. For equal s the same two prices give the second pair's power. Thus only \(o(n)\) pairs admit **any** solution with either image in \(Z'\), by splitting neighboring pairs into two disjoint lists.

Where each site has exactly one power, the only remaining possibilities are
\[
                  a\in\{P_i,P_j+2\},\qquad
                  b'\in\{P_i+2,P_j\}.
\]
The two choices taking both site powers or neither give \(D_0\equiv2\bmod4\), impossible. This proves item 3.

## 5. Large even powers

Within each block insert the missing lattice sites. Let its resulting site count be r. Drop also all E sites with \(P_i\ge r/100\). On the rest use [the aligned count](mixed_aligned.md#counting-lemma) with \(S'\le\max(8,2r/100)\) strictly larger than the retained powers. It gives
\[
                        r\le14 h+8S'+6
\]
where h includes the just dropped sites. The number of blocks is at most \(B+1=o(n)\). Summing shows that \(\Omega(n)\) sites were dropped for their even power, since all original holes together cost only \(o(n)\). As \(L_I\le2r\), this proves item 4.

Thus any escape here requires simultaneously large even powers and very sparse small odd prices at many sites of growing blocks. A lower bound on the number of all prices through the actual maximum does not imply a lower bound on the odd fraction in the specified initial segments. [Finite checks](check_plain_parity_images.py) and [receipt](check_plain_parity_images.txt) verify image collisions and auxiliary arithmetic only.
