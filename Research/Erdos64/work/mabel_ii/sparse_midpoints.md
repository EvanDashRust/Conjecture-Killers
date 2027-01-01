# A sparse midpoint recurrence and the cost of removing direct rungs

1 January 2027 UTC. We strengthen [the midpoint transfer](midpoint_growth.md) in the sparse range, without an arithmetic removal theorem. This gives a quantitative cheap progression when the obstruction by direct unit rungs is absent. Here a unit rung means a direct edge in a parallel alternative, not an arbitrary bare link in a rigid opening.

## 1. A finite estimate with a per-entry exception count

Let \(n=2^a\ge2\), \(A,W\subseteq\mathbb Z/n\mathbb Z\) and \(0<\epsilon\le1\). Suppose \(|W|\le(1-\epsilon)n\). For every \(x\in A\) allow at most r bad partners \(y\in A\), meaning that some solution of \(2z=x+y\) is outside W. Then
\[
                      |W|\ \ge\ 1.1|A|-110r/\epsilon .            \tag{1}
\]
This bound is useful without a density hypothesis on A.

Put \(q=|A|\). Assume \(q>0,\ r\le\epsilon q/100\), and suppose \(|W|<1.1q\). Use \(G=\mathbb Z/(n/2)\mathbb Z\) and the two sets \(X_i=\{a:2a+i\in A\}\) there. Let Z be the set of positions of G with **both** lifts in W. Then \(|Z|<0.55q\) and for every \(x\in X_i\) the translate \(x+X_i+i\) misses Z at at most r of its positions. Hence \(0.44q\le |X_i|\le0.56q\) for both i.

Write \(s=|X_i|\). For any \(d\in X_i-X_i\) the overlap of \(X_i\) and \(X_i+d\) has size at least \(2s-2r-|Z|>2s-0.57q>0.7s\). Thus \(D_i=X_i-X_i\) is a subgroup. Indeed overlaps of size above half intersect inside \(X_i\) for any two differences, showing their difference belongs to \(D_i\). Counting representations gives \(s\le|D_i|\le s/0.7\). Both subgroup sizes are in \([0.44q,0.8q]\), so the subgroups coincide by the powers of two and cyclicity.

If this common subgroup is proper, it consists of even positions of G or a subset thereof. Each \(X_i\) is contained in one coset. Therefore the chosen translates \(x+X_i+i\) for the two i have opposite parities and \(|Z|\ge q-2r\), impossible. If the subgroup is the whole group, each element of G has at least \(2s-|G|\ge0.4|G|\) representations as \(x+y+i\) with \(x,y\in X_i\). The absent \(\epsilon |G|\) or more elements cost at least \(0.4\epsilon |G|^2\) bad ordered pairs, whereas \(rs\le0.02\epsilon|G|^2\). This proves the contradiction. For \(r>\epsilon q/100\) the right side of (1) is negative.

## 2. A backward recurrence

Use a ray of the [parallel hierarchy](midpoint_growth.md#3-a-bound-for-arbitrary-opposing-even-choices) with fixed cap bound J. Suppose the terminal maxima are bounded by p and the forced-choice count for every global price is at most \(l=\lceil 3\log_2(2p)\rceil\). Such a ray exists by the cited argument. Take a dyadic D sufficiently large relative to J. Partition the depth axis \(0,\ldots,h-1\) into blocks \(I_i=[iD/2,(i+1)D/2)\), allowing a last partial block. Let \(b_i\) count all unary sites there and \(u_i\) those with direct unit rungs. Use zero for sites outside the tree.

For a full preceding block \(I_{i-1}\), \(i\ge1\), apply [the two-shift test](midpoint_growth.md#2-a-line-to-circle-transfer) to the source \(I_i\cup I_{i+1}\). Use the distinct images of the even powers on the \(b-u\) nonunit unary sites, omitting at most \(O(J+1)\) near the ends. At each image at most \(2l\) partners are bad. For each target dyadic and charged earlier binary site the partner is fixed. The blocked positions on the circle are both lifts of the unary sites of \(I_{i-1}\). By [aligned service](../astra63/mixed_aligned.md#counting-lemma) they miss at least a fixed fraction, say \(1/30\) for large D. Thus (1) gives
\[
               b_{i-1}\ge c(b_i+b_{i+1})-c(u_i+u_{i+1})-K,
                \quad c=11/20,\qquad K=C(J+1+l)                  \tag{2}
\]
with an absolute C. The same rule holds on a partial source at the end, since the actual tests are all earlier than the sources.

Let \(\lambda>1\) be the positive root of \(\lambda^2=c\lambda+c\) and \(\theta=c/\lambda\). For \(s_i=b_i+\theta b_{i+1}\), (2) says \(s_{i-1}\ge\lambda s_i-c(u_i+u_{i+1})-K\). Iterating gives
\[
           b_i\le 2D\lambda^{-i}+\frac{K}{\lambda-1}
              +c\sum_{j=1}^i\lambda^{j-1-i}(u_j+u_{j+1}).       \tag{3}
\]
In particular a long interval without direct units on the ray can pay only \(O(J+\log(2p))\) unary sites per block once it is at least \(C'\log(2p)\) blocks past its start. Here we may restart the block numbering at any position. All applications below use \(D\le p\). Only the preceding and following blocks indicated in (3) enter the price estimate.

The same per-entry test in a source window applies to **every** list of distinct even price images \(a=i'+c'/2\) whose source depths \(i'\) are in that source window and for which the images themselves stay in the window. These can be prices in the taken branch, in the other branch or at unrelated continuations below their indicated nodes. The relevant reflection site belongs to the preceding block, so it precedes both source depths even without trimming. Thus their number is \(O(b_{i-1}+l)\).

## 3. Short height when there is no direct option

Assume every node of the whole plain hierarchy has minimum price at most B, with \(B\ge1\), and no direct rung anywhere in it. Then
\[
                         h=O_J((B+1)\log^2(2p)).                 \tag{4}
\]
In fact choose D the largest power of two below \(h/(C''\log_2(2p))\), with \(C''\) sufficiently large. If D is too small compared with \(J+B\), the conclusion is immediate. Otherwise \(D\ge 16(J+B+1)\). In a full block in the middle third of the ray, (3) gives \(b_{i-1}=O(J+\log(2p))\), using \(h\le p\) and sufficiently large \(C''\).

Every node with room for \(B+1\) levels below it can reach some nonunit unary cap within B steps. Indeed follow a minimum-price path, paying two at each continuation. It must stop on a cap since the bottom cannot be reached at that cost. At a nonunit cap an actual even power at most J is available. Lift this price back to the starting node. The resulting even image lies between the starting depth and that depth plus \(B+J\). There are \(\Omega(D/(B+J))\) different such images with sources in the first block of the source window, by spacing the starting depths. They stay in the window. The final count of §2 bounds this by \(O(J+\log(2p))\), proving (4).

This proof uses the cost to a cap **somewhere below the current ray node**. The minimum-price route need not follow the ray. Just counting the caps met on the chosen ray would not give the lower bound on images.

## 4. A consequence on the cost scale of a true raw

Take the ordinary data of [the low-price grid](power_grid.md#1-the-scale-and-the-alternatives) with fixed r, maximum p and minimum d. In a derivation with no direct parallel alternative there is a true step-two progression of \(r+1\) terms at cost at most
\[
                          d+p2^{-\alpha\sqrt{\log_2(2+p)}}
\]
for sufficiently large p. Indeed under failure the [tree extraction](power_grid.md#2-the-tree-search-at-a-decreasing-relative-scale) gives a plain hierarchy of height \(\Omega_r(p2^{-2\alpha\sqrt{\log_2(2+p)}})\). Drop its first layer if needed so every remaining node is proper. The uniform proper minimum is \(O(p2^{-c_0\sqrt{\log_2(2+p)}})\) for \(c_0>10\alpha\), contradicting (4). The absence of direct alternatives is needed only in that extracted hierarchy.

More generally the same height bound holds if every node with room for B levels has some **even** price at most B, and the ray used has no direct rungs. Use those even prices directly at the last step. The full-tree assumption in (4) was one sufficient way of supplying those prices. The proof has not ruled out hierarchies with many direct unit exits.

## 5. A lower count even when direct alternatives are allowed

Fix an integer \(m\ge2\). At the price scale of §4, reduce the absolute \(\alpha>0\) if necessary. Suppose the prices of X through \(d+p2^{-\alpha\sqrt{\log_2(2+p)}}\) do not contain a full coset of the subgroup generated by two modulo m. Then there is a plain hierarchy from [the grid extraction](power_grid.md#2-the-tree-search-at-a-decreasing-relative-scale) in which, on all but an \(O(1/p)\) proportion of fair rays, there are at least
\[
                           2^{\alpha\sqrt{\log_2(2+p)}}           \tag{5}
\]
different unary levels with **direct** rungs. More precisely on each such ray every internal interval of \(O_m(p2^{-4\alpha\sqrt{\log_2(2+p)}}\log^2(2p))\) levels, with the constant sufficiently large, has a direct rung. The assertion about every interval uses a lower threshold on the length, as specified below.

Use \(V=2^{\alpha\sqrt{\log_2(2+p)}}\) and \(B_1=\lfloor p/V^4\rfloor\). Take \(r=m\) in the extraction, since a step-two progression of \(m+1\) terms suffices for the missing coset. Its height h is \(\Omega_m(p/V^2)\) and all lifts \(a+2i+z\) at depth i for \(z\le B_1\) are in budget. There is a residue of depths modulo m on which **no node can have a direct exit**. Indeed otherwise \(a+2i+1\) at those exits covers the entire parity coset containing \(a+1\).

We claim that every vertex with \(B_1\) further levels available has an even price at most \(2B_1+J\). If not, its entire descendant tree through \(B_1-1\) levels has only unit caps, since a nonunit cap gives a power through J and lifts by adding at most \(2B_1\). At the specified residue of absolute depths in the first quarter of that tree every node is binary. All its power witnesses are even and must continue to the bottom of the quarter, since they cannot stop on a unit. Indeed each has price at least \(B_1\) since it must even continue through the rest of the first \(B_1-1\) levels. These rows have at most \(q=O(1)+4\alpha\sqrt{\log_2(2+p)}\) colors. The [row induction](power_grid.md#3-the-grid-at-all-smaller-moduli) gives a contradiction since \(D_q\le p^{1/4}\) after reducing \(\alpha\), whereas there are at least \(B_1/(4m)-2\) rows. This proves the claim.

Take a fair ray with the simultaneous forced-choice bound of §2. No interval of \(C_m B_1\log^2(2p)\) consecutive levels can be free of direct rungs for a sufficiently large \(C_m\). Apply (2)–(4) inside that interval, restarting at its first level. The middle third has at least \(B_1\) levels left, so use the even prices just proved, with \(B=2B_1+J\) in the argument of §3. The whole subtree need not omit direct rungs in this application. Enlarging \(C_m\) contradicts the resulting bound. Taking disjoint such intervals along the ray supplies \(\Omega_m(V^2/\log^2(2p))\) direct rungs, proving (5).

Consequently one can allow direct rungs and still obtain a cheap full parity coset if the number of direct parallel alternatives encountered along any one descent is less than (5). This is a restriction on actual direct occurrences, not on how often one sees the same residue. It makes no degree assertion about a general hierarchy.
