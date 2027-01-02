# Pass 839 — Broken Chain: bounded-power nested strips have finite length; long dense strips pay unbounded truncated volume

**Status: an actual new uniform price-growth theorem for dense nested powered strips, with explicit finite constants.** It does not need a near-maximal top gap, maximum degree, minimum-order size comparison, or any disputed path exponent. At the graph level it gives a quantitative obstruction to linear-ball growth whenever a linear number of private nested records nearly cover their two rails sufficiently deep in the ball. A general extraction of such coverage from the Pass 815 corridor is still missing.

## 1. The local arithmetic that the actual physical cycles impose

Let two disjoint segments of a real path contain the two ends of m actual, pairwise open-vertex-disjoint ears. Their endpoints are distinct and matched in exactly decreasing order, with consecutive left endpoints one edge apart and consecutive right endpoints one edge apart. Write their actual powered prices \(p_0,\ldots,p_{m-1}\), all in \(\{1,2,4,\ldots\}\) (price one means a chord). For every pair i<j the two ears and the two intervening real rail segments form a simple physical cycle of length
\[
                       p_i+p_j+2(j-i).                        \tag{1}
\]
In a dyadic-free graph none of these integers is a power of two. No assertion is made about traversing all the ears simultaneously. The hypothesis of consecutive endpoints on both rails is essential.

Call a finite positive power sequence satisfying (1)'s exclusion admissible. The exact initial exhaustive experiments find maximum lengths 1,3,7,15,31 for largest allowed price 1,2,4,8,16 respectively. The extremal ruler-shaped examples are not the only extremizers. We do **not** claim the observed formula \(2M-1\) for every maximum power M; the following general theorem is independently proved.

## 2. Endpoint packing

For a sequence of length n define two integer endpoints at each record:
\[
                       l_i=2i-p_i,\qquad r_i=2i+p_i .
\]
All left endpoints are distinct: if \(l_i=l_j\) for i<j, then \(2(j-i)=p_j-p_i\), and (1) equals \(2p_j\), forbidden. All right endpoints are distinct by the symmetric argument.

Choose any power M≥1, and retain for the following count only indices with \(p_i\le M\). Let h be the number omitted and c the number of labels equal to one. The sets of retained left endpoints and retained shifted right endpoints \(r_j-4M\) are disjoint. Indeed equality means
\[
                         4M=p_i+p_j+2(j-i).
\]
Since \(p_i+p_j\le2M\), it implies j>i, and violates (1). Both sets lie in the integer interval \([1-4M,2n-3]\), which has \(n+2M-1\) odd integers and \(n+2M-2\) even integers. A label contributes odd endpoints if and only if it equals one. Thus
\[
  \boxed{\,2c\le n+2M-1,\quad
                 2(n-h-c)\le n+2M-2.\,}                    \tag{2}
\]
In particular \(|c-n/2|\le h+M\). This is an exact finite counting inequality; there is no restriction on the omitted prices or on the overall magnitude of the true receiver.

Adjacent labels one are impossible, since their physical pair cycle has length four. Call a transition bad if both its labels are not one. Its count is \(n-1-2c+e_1\), where \(0\le e_1\le2\) counts ends labeled one (also valid for a singleton). By (2) there are at most \(2h+2M-1\) bad transitions. Splitting at each such transition gives at most \(2h+2M\) alternating blocks of labels one and non-one.

In each such block, keep only the non-one labels and divide their prices by two. They occurred at successive positions spaced exactly two apart. Their new positions are consecutive, and (1), divided by two, proves the resulting positive-power sequence is itself admissible. If the smaller expression were a dyadic number at least four, the original would be its double. This argument is independent of the size of the discarded one labels' actual open paths.

## 3. Effective bounded-price strip ceiling

If all prices are at most M, there are no omitted labels in §2. Let \(N(1)=1\), and recursively choose
\[
                         N(M)=2M(2N(M/2)+1),\qquad M\ge2
\tag{3}
\]
for power-of-two M. Every alternating block at scale M has at most \(N(M/2)\) non-one labels, hence length at most \(2N(M/2)+1\). There are at most 2M blocks, proving by induction that its entire dense strip length is at most N(M).

For M=2^k this gives the explicit (loose) bound
\[
              N(2^k)+1\le2^{\,1+2k+k(k+1)/2}.
\tag{4}
\]
The crucial difference from Pass 838 is that *all* powers up to M may mix in the strip. The proof is not a same-color forbidden-difference count, and is no longer limited to finite checked k. A large nested dense strip must contain an unbounded powered price, or break into smaller gapped strips.

## 4. Much stronger: the average price must diverge, even after truncation

The maximum price alone can hide in one huge label. The following effective theorem prevents that escape.

For every real \(A\ge1\) there exist finite integers \(S_*,n_*\) such that every admissible positive-power sequence of length n≥n_* and every cutoff S≥S_* satisfy
\[
                     \boxed{\frac1n\sum_i\min(p_i,S)>A.}       \tag{5}
\]
Both thresholds depend only on A, not on the true graph order, receiver price or individual labels. Here is an explicit construction. Let \(k=\lceil2A+1\rceil\), \(\epsilon=2^{-k-3}\). Working backwards for \(j=k-1,\ldots,0\), put
\[
 F_j=\prod_{t=j+1}^{k-1}2M_t,\qquad
 M_j=\text{least power of two at least }\max(1,2kAF_j/\epsilon).
\]
Use
\[
            S_*=\max_{0\le j<k}2^j M_j,\qquad
            n_*=\left\lceil2M_0 F_0/\epsilon\right\rceil .
\tag{6}
\]
The numbers can be astronomically large, but are explicit.

Suppose to the contrary the initial sum of truncated prices is at most An. At level j keep a collection of nonempty admissible sequences of actual powers divided by \(2^j\); let their total length be n_j and number of blocks b_j. Initially \(n_0=n,\ b_0=1\) (the subscript here is the level index, not the threshold \(n_*\)). Each record is a disjoint surviving original position. Write c_j for the total number of labels one at this level, and h_j for the number with scaled label exceeding M_j. Since \(S/2^j\ge M_j\),
\[
                          h_j/n\le A/(2^jM_j).
\]
Apply (2) in each block and split it at bad adjacencies. With
\(\delta_j=h_j/n+M_j b_j/n\) we obtain
\[
 |c_j-n_j/2|\le\delta_j n,\quad
 n_{j+1}=n_j-c_j,\quad b_{j+1}\le2h_j+2M_j b_j=2\delta_j n .
\]
Level j+1 consists of the rescaled non-one subsequences in the alternating blocks; empty ones are omitted, so this is an upper bound on their number. Each is admissible by §2. The initial bound and the subsequent recurrence are
\[
 \delta_0\le A/M_0+M_0/n,\qquad
 \delta_j\le A/(2^jM_j)+2M_j\delta_{j-1}\quad(j\ge1).
\]
Unfold this inequality. Every inhomogeneous term, after all its later factors through level \(k-1\), is at most \(\epsilon/(2k)\), by the backward choice of M_j and F_j. The initial-block term \(M_0 F_0/n\) is at most \(\epsilon/2\). The same upper bounds apply at any earlier stopping level. Therefore \(\delta_j\le\epsilon\) for all j<k.

Inductively \(n_j\ge n/2^j-2\epsilon n\), so \(c_j\ge n/2^{j+1}-2\epsilon n\). These removed labels are disjoint original positions of price exactly \(2^j\), below the chosen cutoff. Their contribution alone to the original truncated sum is at least
\[
    \sum_{j=0}^{k-1}2^j c_j
       \ge n\big(k/2-2\epsilon(2^k-1)\big)>An .
\]
The last inequality uses \(k/2\ge A+1/2\) and the loss smaller than 1/4. This contradiction proves (5). In particular, rare enormously priced ears cannot conceal a bounded average of *truncated* private-path lengths in a long perfectly nested dense strip.

For example at A=2 the explicit construction gives a cutoff \(2^{223}\) and a length threshold below \(2^{443}\). These bounds are not optimized. The independently checked finite constants are arithmetic only and have no dependence on the minimum-order parameter N.

## 5. Transfer to a completed thin radial ball, and the exact remaining extraction

The theorem has a physical volume consequence. Suppose a selected strictly nested matching of m private powered ears has distinct endpoints on two path intervals. Let h be the total number of unmatched rail sites between the extreme selected endpoints on those two intervals. In increasing left/decreasing right order, every transition not consecutive on both rails consumes at least one such hole. The matching therefore splits into at most h+1 dense strips. At most \((n_*-1)(h+1)\) records lie in strips shorter than \(n_*\). For S≥S_* equation (5) gives the sum bound
\[
                   \sum_i\min(p_i,S)
                 \ge A\max\{0,m-(n_*-1)(h+1)\},             \tag{7}
\]
strict if a qualifying strip exists. This is now a mixed-power hole bill, not the one-color restriction of Pass 838.

Assume the actual selected left anchors are inside \(B_{R-S}(v)\). Walking along each genuine ear for S edges shows at least \(\min(p_i-1,S)\) of its private open vertices lie in \(B_R(v)\). Different selected ears have disjoint open parts. Hence
\[
                  |B_R(v)|\ge\sum_i\min(p_i-1,S)
                             \ge\sum_i\min(p_i,S)-m.          \tag{8}
\]
If a fixed-A_0 near-linear completed ball contains \(m\ge c(R+1)\) such records for some fixed c>0, with S≥the fixed cutoff in (6) for \(A=2(A_0/c+1)\), then (7)–(8) force
\[
                         h+1\ge \frac{m}{2(n_*-1)}.          \tag{9}
\]
Indeed \(\sum\min(p_i,S)\le A_0(R+1)+m\le (A_0/c+1)m\). In particular a growing family of such dense nested strips with h=o(m), linear count, and anchors with a growing depth margin is impossible in completed near-linear balls, **even without a bound on the actual powered ear prices**. This is an absolute fixed-A exclusion of that specific radial obstruction. It does not assert that Pass 815's block-rich corridor necessarily contains one of these matchings. That extraction, especially when several interleaved nested families fill each other's holes or high-degree contact labels are reused, is the outstanding physical step.

## 6. Coordination and adversarial controls

[Mabel II latest 9069e73b706f2824f4c22da496cf300277e646da](https://github.com/EvanDashRust/Conjecture-Killers/tree/9069e73b706f2824f4c22da496cf300277e646da/Research/Erdos64/work/mabel_ii/expansion) now proves the stronger general all-gap bound [radial_grid_tail.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/9069e73b706f2824f4c22da496cf300277e646da/Research/Erdos64/work/mabel_ii/expansion/radial_grid_tail.md),
\[
                             H<P/3+64(W+1).
\]
Its contracting integer interval argument, actual two-ear reversal, and Hall assignment have the intended strict inequalities; the finite site-deficit and noncrossing-contact inputs are retained as named dependencies. This asymptotically supersedes the near-half specialized top-gap result of Pass 838. It does not replace that pass's actual matching/hole geometry, nor prove an absolute gap bound. The new terminal endpoint partition and expansion results use additional guarded quantitative dependencies; they are not taken as unconditional unrestricted vertex ceilings here.

The old exact growing Phase II scalar models were retested at every adjacent intercluster gap with this additional Mabel inequality. Result: 44 of 60 families survive the bounds; the all-windows-top one-receiver and widened two-comparable-receiver models both still pass. Thus even the coefficient one-third alone does not close the receiver escape.

It is essential not to confuse strict nesting with general interleaving. An exact pair-only countercontrol repeats a four-position permutation \(b=(0,2,3,1)\) on the second rail oriented in the nesting direction, with prices \(p=(2,2,2,1)\). Every increasing pair in the original opposite orientation within a repeat has zero reversal saving. Every same-repeat pair avoids a power in its two-ear cycle. Across repeats the cycle lengths have nonzero residue modulo eight; the first adjacent-period lengths are also non-dyadic. This survives *all these pair-only* constraints at bounded price and full endpoint coverage. It is **not** a physical dyadic-free strip: the graph on two eight-site rails and two repeats has a genuine 16-cycle using four ears, explicitly verified in the script. Any generalization from (5) to mixed interleavings must use additional physical cycle constraints, not simply assert that all ascending zero reversals can be removed.

[Controls](check_pass839.js) and [receipt](check_pass839.txt) exhaust the finite price experiments p≤16 (3,210,380 search nodes at the largest cutoff), replay 547,217 endpoint-packing checks, 734,801 alternating blocks and 519,282 nested rescaling tests, and verify the finite threshold recurrence exactly. The periodic pair countercontrol and real four-ear 16-cycle are checked separately. [Updated scalar control](check_pass839_models.js), [receipt](check_pass839_models.txt). These are deterministic synthetic and arithmetic controls accompanying the analytic argument, not end-to-end Lean or a true minimum census.

**Next:** extend the private-strip coverage extraction and exploit real cycles using four or more ears to eliminate the zero-reversal mixed-order escape. Keep the genuine graph instance, not merely the pairwise arithmetic. No universal class or vertex ceiling and no final resolution of Erdős #64 is asserted.
