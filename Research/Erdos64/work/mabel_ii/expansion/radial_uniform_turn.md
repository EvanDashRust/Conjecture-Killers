# One early turn gives a superquadratic activation bill

1 January 2027 UTC. This strengthens [the volume-or-exposure conclusion](radial_uniform_activation.md#3-activation-costs-volume-or-exposure) and [the previous disjoint-ball argument](../../astra63/thin_balls.md). One early change of block on a single root geodesic supplies a binary test. Its first activation already charges the radius to a genuine cycle. The number of exits, the number of serial chains exposed, and the number of their shared exterior labels are absent from the resulting bound.

The quantitative inputs are [the guarded all-scale path proof](radial_uniform_all.md), [the finite signed displacement test](shared_margin_damage.md) and [the connected quotient representative](expander_quotient_support.md) with those two uniform inputs. They have the same dependencies and limitations as there. The initial articulation test also works with the weaker fixed-coefficient path estimate in [Vivian 806](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ddf53e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md) at a fixed linear ball multiplier. The power rate here uses the stronger inputs.

## 1. Parameters and statement

Let \(0<\delta\le1/4\) be at most the exponent of [all-scale paths](radial_uniform_all.md#1-statement-and-order-convention). Write
\[
                 b=\frac1{2-\delta},\qquad
                 p=\frac b{1-b}=\frac1{1-\delta},\qquad
                 q=\frac1{1-b}=1+p>2 .
\]
These are local symbols, in particular p differs from the smaller mixed-radius exponent in the earlier activation note.

Let H be finite, simple, dyadic-free and 2-connected with at most one site below degree three and order \(n\le2N\) for the one-defect comparison N. Write \(B_r(v),S_r(v)\) for actual closed balls and exact spheres in H. Fix \(A\ge1,\ 0\le s<\delta\). Consider any completed integer radius R at v, sufficiently large in terms of A and s, with
\[
                  |B_R(v)|\le A R^{1+s}.                        \tag{1}
\]
Then
\[
                      n\gg R^q/\log^p(2R).                      \tag{2}
\]
More generally, disjoint such balls, even of different completed radii \(R_i\), satisfy
\[
            \sum_i R_i\ll n\left(\frac{k}{n}\log(2+n/k)\right)^b
                  \qquad (k\text{ balls}).                      \tag{3}
\]
Thus the number of disjoint balls of radii at least R with the respective volume bounds is \(O(nR^{-q}\log^p(2R))\). There are \(O_A(n R^{s-p}\log^p(2R))\) roots with **any** completed radius at least R satisfying (1), with constants also depending on s. Both global conclusions hold at an ordinary minimum with a cutvertex by the two-lobe reduction in §6. None of (1)–(3) requires a maximum-degree hypothesis or a common root.

## 2. One early turn

Choose \(r\in[R/2,3R/4]\) by averaging so \(|S_r(v)|\ll A R^s\). Let \(W=H[B_r(v)]\). Then
\[
             |W|\le A R^{1+s},\qquad z(W)\le1+|S_r(v)|.
\]
Fix one root geodesic reaching level R. Its initial \(\lfloor R/8\rfloor\) edges cannot lie in a single block of W. Otherwise this one path in a nonbridge block, by the uniform estimate in W itself, has order at most
\[
                  C |W|^{1-\delta}(1+z(W)+|W|/N)^\delta
                                      \ll_A R^{1+s-\delta}=o(R).
\]
Consequently at an internal site x of this initial segment the two geodesic edges belong to different blocks of W. Their other ends are in different components of \(W-x\), since a path between them off x would put the edges on one simple cycle in W. This argument also finds a transition when some of the initial edges are bridges.

At any such x consider any incident component C of \(W-x\). Take the parity functional on the binary cycle space of H
\[
             f_{x,C}(Z)=|Z\cap E_H(x,C)|\bmod2.
\]
It kills every cycle of W. It is nonzero on the ambient graph, since an edge from x to C and an edge there to another component lie together on a simple cycle by connectivity of \(H-x\). Call the test active in a subgraph X when it is nonzero on \(\mathcal C(X)\). This means exactly that X contains a simple cycle through x using one incidence to C and one outside C. The implication from a general even set follows by decomposing it into simple cycles.

Every witnessing simple cycle must leave \(B_r(v)\). Its two directions from x to their first exits each cost at least \(r+1-\operatorname{dist}_H(v,x)\ge3R/8\). In particular it uses at least \(R/2\) distinct edges with both ends in \(B_r(v)\) for large R. This is a physical spending rule on **any** witness, and does not assume that a witnessing cycle is shortest.

## 3. Simultaneous witnesses in a smaller activation host

For k disjoint balls as in §1 choose any one such early functional per ball. Let X be any subgraph of H in which they are all active, with order w and z sites below degree three. It need not contain all of the balls. Let h be the rank of their restrictions to \(\mathcal C(X)\). Then
\[
             \boxed{\displaystyle
                  \sum_i R_i\ll z+w\left(
                          \frac h w\log(2+w/h)\right)^b .}       \tag{4}
\]
We can take \(1\le h\le k\) for a nonempty family.

A functional may be nonzero on several blocks of X if the tested host omits parts of the original balls. To account for their **joint** rank, minimize the total number of edges of a subgraph of X whose image surjects onto the joint image, with the restriction that in each nonbridge block of X the nonempty selected edges there form one connected subgraph of that block. Empty selections are allowed, and no bridges of X are used. The whole X with its bridges omitted is feasible. Each selected subgraph in one block has no leaf. Any nonzero even set in the selected union with zero joint image has a nonempty selected block portion. Deleting one edge on that portion keeps its block selection connected and the global image onto by toggling. Thus the full selected cycle rank is h and selected block ranks sum to h. Every positive-rank block selection is a minimum connected representative for a quotient of its ambient block of precisely its own rank as follows.

Let \(V_K\) be its contribution to the joint image. These subspaces are in direct sum by injectivity of the joint restriction. The quotient by the sum of the other selections' images maps \(\mathcal C(K)\) onto a space of dimension \(\dim V_K\). If a smaller connected representative in K for that quotient existed, the replacement together with the unchanged selections in the other blocks still surjects onto the entire image. This contradicts the optimization. In particular **the original globally selected union** has a simple witness for each original functional by surjectivity and decomposition. No arbitrary choice of representatives of projected columns has been used.

For each contributing K of order \(w_K\), low count \(z_K\) measured in the block and rank \(h_K=\dim V_K>0\), [the quotient support theorem](expander_quotient_support.md#1-the-support-bound) bounds the number of cyclic edges in its selection by
\[
             O\left(z_K+w_K
                    \left(\frac {h_K}{w_K}\log(2+w_K/h_K)\right)^b
                                                         \right).
\]
Section 4 checks the uniform inputs. The orders sum to at most \(2w\), the internal low counts to \(O(z+h)\). For the latter, each leaf block of a nontrivial block tree has a private original low site or is of order at least N by the one-defect comparison. There are at most four such large blocks by the block order sum and \(w\le2N\). The branching degrees of the block forest therefore cost \(O(1+z)\), leaving at most two extra articulation incidences per selected block. Components consisting of one block have no additional joint cost. Concavity of \(x\log(2+1/x)\) and of the power b gives a total of the stated order in (4).

For every functional take a witnessing simple cycle inside the very same union of selected subgraphs. Its internal spending in §2 charges cyclic edges in this union. The charges for the different balls are disjoint because they use edges with both endpoints inside their own balls, even if the cycles overlap elsewhere or are identical. This proves (4). There is no claim that different functionals must be independent.

## 4. Uniform inputs to the quotient estimate

The [kernel replacement and subdivision](expander_quotient_support.md#2-a-replacement-in-the-kernel) are order-free and applied inside one actual nonbridge block K. The only quantitative rows needed in that proof are as follows.

* A packing of m disjoint paths in K costs \(O(w_K((1+z_K+m)/w_K)^\delta)\) by [the guarded result at arbitrary order](radial_uniform_all.md#1-statement-and-order-convention), because \(w_K/N\le2\). It applies to the aggregate Menger family in the off-representative neighborhoods and again to the disjoint displacement witnesses.
* In each retained connected neighborhood Y tested at distance d and interval width u, use [finite displacement](shared_margin_damage.md#4-bands-and-displacement). Its \(T=1+\lceil\log_2(1+u/d)\rceil+\lfloor |Y|/N\rfloor\) is at most three times the corresponding unaugmented logarithmic factor, since \(|Y|\le2N\). This gives the needed constant fraction of d paths of length at least a fixed multiple of \(d/T\) at failed signed comparisons. The threshold constant in the low and logarithmic test can be reduced by three. All individual margin tests in that proof are strictly below N after its stated order debits.
* The [final parity test](expander_quotient_support.md#5-returning-to-actual-cycles) is performed one simple circuit at a time on the actual disjoint neighborhoods. No replacement must preserve its originally chosen image in that last test.

Thus the exponent b and coefficient above are independent of N under the indicated written inputs. No minimum-order comparison takes place on the subgraph obtained by suppressing paths or projecting functionals.

## 5. Volume or a thick sphere, from the first active turn

For one ball, in any activation host of order w and low count z, (4) gives
\[
                        R\ll z+w^{1/q}\log^b(2+w).
\]
Either \(z\gg R\), or \(w\gg R^q/\log^p(2R)\), using \(b q=p\) and first disposing of \(w\ge R^q\). This proves (2) on H itself. Let \(t_*\) be the least radius where **any** of the early tests of §2 is active in the induced ball. It exists by 2-connectivity and exceeds r. Use the first activating test at all larger radii. At every \(t\ge t_*\) before reaching the fixed volume threshold \(c R^q/\log^p(2R)\),
\[
                                  |S_t(v)|\gg R .
\]
The low sites inside this host are confined to the last sphere and at most one old site. Therefore that volume is reached by radius
\[
         \min\left(\operatorname{ecc}(v),\
                    t_*+O(R^{q-1}/\log^p(2R))\right)
\]
by adding disjoint spheres and using (2) at the final radius. If already \(t_*\le c'R^{q-1}/\log^p(2R)\), this is an intrinsic lower bound at that polynomially larger radius. No such upper bound on \(t_*\) is inferred from the premise (1). In particular a single early activation suffices, without measuring whether half the available positive reserve has activated.

## 6. Disjoint and mixed radii

In the whole H, all tests are active and \(z\le1\). Apply (4) with \(h\le k\) to get (3). Let \(\bar R=k^{-1}\sum_i R_i\). If \(n/k\ge\bar R^q\) there is nothing to show. Otherwise \(\log(2+n/k)\ll\log(2+\bar R)\), so
\[
                  k\ll n\,\bar R^{-q}\log^p(2+\bar R).
\]
This also bounds k with any common lower bound R on the radii, by monotonicity at large R.

At an ordinary minimum with a cutvertex, the [two actual lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex) are one-defect minima of order N. On one center geodesic of length \(R_i\) a contiguous portion of at least \(R_i/2\) edges lies in one lobe. Its middle supports a completed intrinsic ball of radius \(\lfloor R_i/8\rfloor\) in that lobe inside the original ball. These replacement balls are disjoint and have the same thinness premise up to a fixed coefficient. Apply the preceding argument separately in the two lobes and sum, using concavity for (3). This step asserts global length and order comparisons. A first activation at a cutvertex of the original host is not assumed.

Finally for every bad root choose a witnessed radius. Use the decreasing-radius disjoint inner-ball selection of [Vivian 807](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ddf53e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-807.md). The selected full balls cover the bad roots. The inner balls are disjoint and each is thin at its own half radius with at most a fixed adjustment to A. Classify the selected full radii in intervals \([T,2T)\) for \(T=2^j R\). At each such scale there are \(O(nT^{-q}\log^p(2T))\) by the disjoint estimate, contributing at most \(O_A(nT^{s-p}\log^p(2T))\) sites. Since \(s<p\), the sum has the order of the first term. This proves the bad-root bound uniformly across all completed radii.

The estimate excludes no finite first witness without an additional lower supply of sufficiently large thin balls or control of their activation. It is compatible with slow expansion across separators and is not a comparison between consecutive volume ratios.

## 7. Consequences without a thinness premise

Two other consequences of the proof isolate the geometric input to the power bound.

**A locally intact block above the activation scale.** In any H of §1 and any connected induced W, all sites at distance greater than
\[
                          L_0=C n^{1/q}\log^b(2n)
\]
from the exterior of W have their H stars in a single block of W, for a sufficiently large absolute C. Indeed an internal split at x gives the parity test for any component of \(W-x\) incident at x. Each witnessing cycle has length greater than \(L_0\) since it must go outside W. The rank-one bound of [the quotient proof](expander_quotient_support.md#1-the-support-bound) in H contradicts this. As the star has at least two edges, its block is nonbridge. Adjacent such stars lie in the same block by their common edge, so this holds throughout any connected set of these sites. In particular in a ball \(B_{r+L}(v)\) with \(L>L_0\) one nonbridge block contains \(B_r(v)\) with all its incident edges. This does not say that the smaller induced ball is itself 2-connected.

**The largest necessary basis length.** Take a minimum-total-length simple-cycle basis of H and a longest member C. Project onto its coordinate in that basis, a single binary functional. Every simple cycle with nonzero coordinate has length at least \(|C|\), or exchange would decrease total length. Thus
\[
                             |C|\ll n^{1/q}\log^b(2n).
\]
This also holds for a minimum with a cutvertex, by its two lobes. This rank-one application reduces the logarithmic loss in the upper endpoint inferred just from [the general basis tail](expander_basis_moment.md#1-statements). No bound on the circumference at this scale is asserted.

The [whole-cut version](radial_uniform_cut.md) charges many initial approaches simultaneously, even when the remaining passages meet at one high-degree label. Run `python -B radial_uniform_turn_check.py` with NetworkX for [finite controls](radial_uniform_turn_check.py) of both notes. [Receipt](radial_uniform_turn_check.txt). The checks compare 630 joint block minimizers, the projected coordinate ranks, actual first-exit portions and disjoint near-foot charges. The fixture graphs may have dyadic cycles.
