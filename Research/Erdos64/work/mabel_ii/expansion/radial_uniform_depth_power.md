# A power saving on full binary depth at a fixed price ratio

1 January 2027 UTC. The [finite gap argument](radial_uniform_depth.md) gives an elementary rate for numerical trees assuming only one adjustable choice at a nonplain split. In a **physical** split we have more. On any descent, either one price is large, which omits many coordinates, or a long stretch of small moves admits every increment in a central interval. Tracking the first scale of each color and counting missing children of nested intervals gives a fixed power saving. Only the absolute terminal cardinality and the unit tests on the actual move terms are needed beyond the binary tree data.

## 1. Finite statement and physical hypotheses

Use the finite tree hypotheses (1)–(2) of [the depth calculation](radial_uniform_depth.md#1-tree-and-bound), with fixed \(0<\nu\le1,\ V\ge2\). Thus the root maximum is p, all minima at least \(\nu p\), every node has a dyadic price, and the gauge offsets on nonroot nodes at each tested t are in \([2t,(V+1)t]\). A move menu is positive and finite. At a split its sibling closure is between zero and the sum of the two move maxima. Require additionally that each move M is either a singleton of price at most two or has a unit pair and
\[
                       |M|-1\ge c\max M                           \tag{1}
\]
for a fixed \(0<c\le1\). Every nonplain split has at least one nonsingleton move. There are constants \(C,\xi>0\) depending only on \(\nu,V,c\) such that the full depth h satisfies
\[
                              h\le C p^{1-\xi}.                  \tag{2}
\]
The constants need no restriction on an individual move as a fraction of p.

For the actual binary splits of [the bounded-ratio selection](radial_uniform_detour.md#3-a-signed-interval-at-bounded-price-ratio), let \(B'\) be the sum of the maxima of the other raw terms in that slot and the nonsingleton shore terms. Each term has low count at most three, both terminal degrees at least two, a unit pair and excess cardinality at least \(c_0\) times its maximum for some fixed \(c_0>0\), by [terminal counting](../../astra63/linear_terminal_unbounded.md) and [the unit theorem](../../astra63/spare_unit.md). A nonsingleton shore has distinct contacts, so such a term is indeed nontrivial. The independent sum adds excess cardinalities at least additively. The fixed unit leads and joins number at most two plus the number of other raw terms. Thus at \(B'\ge1\) the maximum of M is at most \(2B'+2\le4B'\), giving (1) at \(c=c_0/4\), decreased if necessary. For \(B'=0\) at most two units occur. A physical nonplain split has a nontrivial move. In particular this applies when one parallel alternative has just one child and the other has other raw terms besides its continuing child.

At fixed \(\nu\), an actual donor of order at most V suffices by [the sibling comparison](radial_uniform_detour.md#2-uniform-shallow-binary-descent). For arbitrary ordinary bodies below N an order bound on one such donor is available separately by [the bare-leaf procedure](../../astra63/ratio_donors.md#fix-the-donor-before-the-gap-threshold), using only the fixed-cap extraction at price one. In the N-free class one can choose a donor of least order in the entire class when it is nonempty, hence certainly no larger than some fixed member of that class. Its use is only with the actual payable root slack in the finite tree. For the abstract statement one may just supply the indicated offset tests without any donor graph.

## 2. One descent and its price axis

Let \(s=1+\lceil\log_2(4/\nu)\rceil\), \(B=B_s+1\), with the finite \(B_s\) of [plain-subtree exclusion](../../astra63/binary_frontier.md#2-a-bound-on-plain-subtrees). We have at most s colors and no full plain subtree of depth \(B_s\). Write \(H=\lceil\sqrt p\rceil+2\). While at least B levels remain, go through plain moves to a nearest nonplain split, at distance less than B. If either outgoing maximum exceeds H take the larger move, otherwise take any variable move. Each successive round uses at most B levels. The chosen last move of every round has a unit pair, since the expensive case has price above two. Finish any short remaining tail arbitrarily.

Let I be the indices of the last moves of the inexpensive rounds. Their closures and both sibling maxima are at most \(2H\), and
\[
                  |I|\ge h/B-1-p/H ,
\]
since move maxima telescope to at most p. Index the ray by \(v_i\), starting at zero, and write \(S_i\) for the sum of the chosen **maximum** prices before the outgoing move at i. These are strictly increasing integers in \([0,p]\).

If \(i,l\in I\), \(i<l\), consider the intervening moves with indices \(i+1,\ldots,l-1\). Write \(T=S_l-S_{i+1}\) and \(J_0\) for the sum of their variable maxima. Each stretch of singleton moves has at most B members. If \(T\ge4B\), then
\[
     T\le J_0+2B(J_0+1),\qquad J_0\ge T/(6B).
\]
Let W be the sum of widths on these moves and m their largest maximum. We have \(W\ge cJ_0\) and the summed cardinalities minus one are at least \(cW\). Apply [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) to the decrements from the maxima of the variable moves. Their gcds are one by the unit pairs. With
\[
                  \gamma=c/(6B),\qquad C_1=2+12/c,
\]
every integer decrement in
\[
                          [C_1m,\ \gamma T-C_1m]                 \tag{3}
\]
is available. If the displayed interval is empty this assertion is vacuous. The price axis used the maximum at each index, so a large m itself gives a gap of coordinate length m, even if (3) cannot be used.

## 3. Fixed scales and finite color profiles

Take
\[
 \rho=\gamma/100,\quad \beta=\rho/(2C_1),\quad M=V+4,\quad
 J_*=\lceil 10(H+B+1)/\rho\rceil,\quad
 K=\lceil 100 M/\beta\rceil .
\]
Use \(t_j=J_* K^{j-1}\) up to the largest integer J with \((V+1)t_J+1\le\nu p\). For all sufficiently large p this is nonempty and \(K^J\) is of order \(\sqrt p\) up to factors depending only on the fixed data.

For each palette power D form the nested sets
\[
        F_j(D)=\{S_i:i\in I,\ (D-L_{v_i})\cap
                                  [-\rho t_j,\rho t_j]\ne\varnothing\}.
\]
At each \(i\in I\) choose one witness \(D_j,r_j\) at scale \(t_j\) in the *other child* y of \(v_i\). Mark the indices j where this color first occurs in this list at i. There are at most s such marked indices. At an unmarked j we have \(S_i\in F_j(D_j)\). Indeed that color had an earlier offset at y of at most \((V+1)t_{j-1}\). Lifting it via one move to y gives an offset of absolute value at most \((V+1)t_{j-1}+H\le\rho t_j\) at \(v_i\).

Group the coordinates \(S_i,\ i\in I\), by the following finite record.

1. For every color D remember the first j with \(S_i\in F_j(D)\), using \(J+1\) if absent.
2. Remember the set of marked scale indices just defined.

There are at most \((J+1)^{2s}\) records, by listing the marked indices increasingly with zero padding. For any group E and any unmarked j, at **each** \(x=S_i\in E\) the color \(D=D_j\) at that site may depend on i, but
\[
                                  E\subseteq F_j(D).             \tag{4}
\]
This uses the first-occurrence record and monotonicity. We have not charged a factor exponential in the total number of scales for a full list of colors.

## 4. Each unmarked scale omits an interval

Fix a group E, one of its coordinates \(x=S_i\), and an unmarked scale \(t=t_j\) with the current sibling offset r of color D. Put \(Z=S_{i+1}+r-c_{v_i}\), so
\[
          2t-2H\le Z-x\le(V+1)t+H .
\]
The interval
\[
                       (Z+4\rho t,\ Z+5\rho t)
\]
lies inside \([x,x+Mt]\). If it misses E it already gives an open gap of length at least \(\beta t\). Otherwise take \(S_l\in E\) inside it. By (4) this same D has an offset \(r'\) at \(v_l\) with \(|r'|\le\rho t\). We have \(T=S_l-S_{i+1}\ge t\ge4B\).

If some intervening move costs above \(\beta t\) at its maximum, its open interval on the price axis misses **all** ray coordinates and lies between x and \(S_l\). This supplies the required gap. Otherwise (3) supplies the integer decrement
\[
                   \Delta=S_l-Z-r'\in[3\rho t,6\rho t],
\]
since \(C_1m\le\rho t/2\) and \(\gamma T\ge100\rho t\). In that case
\[
                    r'-(S_l-S_{i+1})+\Delta=c_{v_i}-r
\]
is an offset of the chosen child \(v_{i+1}\) at D. Together with r at its sibling this violates the physical closure at \(2D\). Thus on **every** unmarked scale and after **each** point x of E there is a gap missing E, of length at least \(\beta t\), inside \([x,x+Mt]\). The alternative with a large move is essential.

## 5. The counting loss is a fixed power

Use half-open intervals of lengths \(L_j=4M t_j\) on one grid for \(1\le j\le J\), and \(L_0=L_1/K\). Each parent has K children. At an unmarked j any parent occupied by E has an empty child. Take the first E point in the parent. If it is in the right half, the initial children are empty. Otherwise its gap from §4 is contained in that parent. This gap contains an entire child strictly inside it, since \(\beta t_j>3 L_j/K\). At a marked j allow all K children. Consequently, for sufficiently large p with \(J>s\),
\[
     |E|\le (2+p/L_J)\, K^s(K-1)^{J-s}(1+L_0)
                        \ll_{\nu,V,c} p(1-1/K)^J .
\]
Here \(L_0\ge1\) eventually and \(L_J=O_{\nu,V}(p)\). Since \(K^J\asymp_{\nu,V,c}\sqrt p\), the final factor is \(O(p^{-\xi_0})\) with
\[
                   \xi_0=\frac{-\ln(1-1/K)}{2\ln K}>0 .
\]
After summing over the polynomial number of records one may take \(\xi=\xi_0/2\). The exceptional \(p/H+1=O(\sqrt p)\) rounds in §2 also fit this loss. This proves (2). It uses no limit of random trees.

The exponent deteriorates with the palette bound and the terminal cardinality coefficient. In particular the proof does not give the same fixed power when \(\nu\) tends to zero. This distinction matters in the [minimum-frontier problem](../../astra63/binary_minimum_frontier.md#6-the-costs-along-an-arbitrary-selected-descent), where the minimum need not be a fixed fraction of the maximum.

## 6. A sublinear bound with no lower ratio hypothesis

Take an arbitrary full physical split tree of the indicated kinds at root maximum p, with one fixed donor order cap V and coefficient c, **without** a lower bound on the root minimum. For any fixed \(0<\kappa<2\), as p grows,
\[
         h=o_{\kappa,V,c}\left(
                    p\,2^{-\kappa\sqrt{\log_2\log_2 p}}\right).    \tag{5}
\]
In the abstract setting with only one unshifted color per node and the analogous gauge data the same argument works for \(0<\kappa<1\).

Suppose to the contrary that h exceeds a fixed positive multiple of the displayed expression along some sequence. Keep only the first \(\lfloor h/2\rfloor\) levels. Every remaining node has minimum at least \(h/2\), since every terminal option still has to traverse the rest of the original full levels with at least one unit per move. Set \(\nu=h/(2p)\). Hence \(s\le\kappa\sqrt{\log_2\log_2 p}+O(1)\). In the physical application at a plain split each of its two outgoing branches has a genuine power including its two leads, by closing the child body with a single fresh bivalent. The child omits the two fork sites and deleting the fresh bivalent embeds the comparison, so the two-site test of the [logical class](radial_uniform_logical.md#1-a-hereditary-class-with-no-minimum-order-parameter) suffices. The powers on opposite branches cannot coincide by doubling. Thus we may use [the stronger plain-row calculation](../../astra63/plain_palette.md#1-pure-binary-splits), taking \(B=2D(s)+2\) with
\[
            D(0)=D(1)=0,\qquad
                    D(j)=D(j-1)+2^{j-2}(1+D(j-2)),
\]
so \(\log_2 B\le s^2/4+O(s)\). In the single-color abstract case use the original recurrence with \(\log_2 B\le s^2+O(s)\).

Use the explicit proof above before absorbing the profile loss. In the physical case choose fixed \(\kappa^2/4<a<1\), or \(\kappa^2<a<1\) in the other case. Then \(B\le(\ln p)^a\) and \(K\le(\ln p)^a\) eventually since K is at most a fixed multiple of B. We also have \(J_*=O(\sqrt p B)\) and
\[
       J\gg\frac{\ln p}{\ln\ln p},\qquad J=O(\ln p),\qquad
                 L_0\ge1,\quad L_J\le 4M p .
\]
All constants in this display are independent of the moving ratio, for the stated sequence. At the retained height the count in §5 gives
\[
         \lfloor h/2\rfloor
            \le B\left(1+\sqrt p+
                C_M p (J+1)^{2s}\exp(-(J-s)/K)\right).
\]
Here \((2+p/L_J)(1+L_0)K^J\le C_M p\) by the displayed bounds. The negative exponent is at least a fixed multiple of \((\ln p)^{1-a}/\ln\ln p\) in absolute value, whereas \(\ln((J+1)^{2s} B)=O((\ln\ln p)^{3/2})\). This contradicts the assumed lower bound and proves (5). Neither conclusion needs a repeated donor at the original unsplit root.

Run `python -B radial_uniform_depth_check.py` here for [finite controls](radial_uniform_depth_check.py) of both deterministic depth arguments. [Receipt](radial_uniform_depth_check.txt). The script tests nested gaps, both signs of the exact sibling cancellation, strict child-grid containment and interpolation margins. It does not realize the asymptotic trees or certify the earlier graph inputs.
