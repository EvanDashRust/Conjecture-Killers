# Transport on a tree of rails with no depth or price restrictions

1 January 2027 UTC. The [single-rail count](rail_tree.md#1-a-single-short-carrier-with-small-extra-costs) suffices at **arbitrary finite depth** with arbitrary relative terminal prices. The proof chooses a path with a counter for each pair of a rail size and a possible terminal price. This supersedes the two additional hypotheses in [the earlier tree argument](rail_tree.md).

## 1. Statement

Take the tree of [rail tree §2](rail_tree.md#2-arbitrary-depth-with-controlled-path-sums). On every rail v of length at most \(m_v\) there are at least \(c m_v\) different stations, in integer coordinates from the entrance. At each such station there is a child attached there or a terminal arm. We may use either in case of choice. The tree is finite. All terminal arms have a common exterior label and are private and licensed for the pair tests with their actual tree distances. There is no price comparison between different leaves.

Let \(K\to\infty\) with every \(m_v,b_i\ge K^{20}\). Give each terminal menu \(A_i\) the count
\[
                    |A_i\cap[1,b_i]|\ge b_i/2-Cb_i/K
\]
and either the fixed-run or the extra location test of [the single-rail result](rail_tree.md#1-a-single-short-carrier-with-small-extra-costs), with the same uniformity. There is **no upper bound** on \(b_i/m_v\). No initial shift is needed. Then from the root some terminal i can be reached with
\[
            \text{cost before the arm}\le b_i/K,\qquad
                  \sum_{v\text{ visited}}m_v\le 4b_i/(cK).                 \tag{1}
\]
We may decrease c to at most one. Moreover \(b_i>A K m_v\) on every visited rail, for any sufficiently large fixed A chosen in advance, by taking K sufficiently large depending on it.

The conclusion does not assert the existence of a terminal in an infinite tree. It applies to arbitrarily deep finite trees with the same fixed branching fraction, uniform lower sizes and actual terminal tests. Neither a bound on the ratio of the path sum to the largest rail nor a bound on the number of price classes is used.

## 2. A finite rule for two choices at each node

Fix a power of two \(A\ge2^{20}\). At each node v give two candidate moves, called S and R, and a threshold \(T_v\in[0,\infty]\). Use different letters here from the common scale K. Let \(m\le m_v<2m\) with m dyadic. There is a single deterministic rule along any path, requiring only the moves, thresholds and sizes already seen, with this property.

Consider a consecutive segment of the generated path and a dyadic H. Suppose \(A m_v\le H\) everywhere on that segment and every R move there has \(T_v\le H\). With \(L=\sum m_v\) on the segment, the total \(m_v\) at R moves and at S moves with \(T_v>H\) is at most
\[
                    \frac{8 L+16H}{\sqrt A}+\frac{8H}{A}.                 \tag{2}
\]
This is useful when H is at most a fixed multiple of L. The direction of the threshold inequality matters.

Keep separate counters \(c_{m,D}\), initially zero, for dyadic \(D\ge Am\), with limit
\[
                              l_{m,D}=\lceil\sqrt{D/m}\rceil .
\]
At a node of size class m consider the indices \(Am\le D<T_v\). If **any** of their counters is at its limit, choose R and reset **all** of those counters to zero. Otherwise choose S and increment each of those counters by one. All other counters remain unchanged. It suffices to take D up to a fixed dyadic cap containing the H's under consideration. In §3 this cap can be set by the largest terminal price before starting.

For a segment as above let \(n_m\) count its nodes of class m. An R move has a triggering D below H. There are at most \(1+n_m/l_{m,D}\) R moves charged to any one such D, even if its first counter value on the segment was positive. The geometric sum of the reciprocals of the limits for \(D\ge Am\) is at most \(4/\sqrt A\). Also
\[
        \sum_{m\le H/A} m\,\#\{D:Am\le D<H\}
             \le \sum_{D\le H}\sum_{m\le D/A}m\le4H/A
\]
where both indices are dyadic. Multiplying by \(2m\) per move in each class instead of m and summing gives at most \(8L/\sqrt A+8H/A\) at R moves.

On the segment the counter at \((m,H)\) is never reset. Hence there are at most \(l_{m,H}\) S moves with \(T_v>H\) at class m. Their total cost is at most
\[
      \sum_{m\le H/A} 2m\,l_{m,H}
          \le 4\sqrt H\sum_{m\le H/A}\sqrt m\le16H/\sqrt A.
\]
This proves (2). A separate budget by rail size avoids charging one large physical step for many constraint scales.

## 3. Selecting the actual path

Write \(h_i=b_i/K\). At any station y define \(r(y)\) to be the least height \(h_i\) of a descendant terminal reachable from y through its attached child with **extra cost at most \(h_i\)** after y and before the terminal arm. For a terminal at y take its own height at zero cost. Use infinity if there is no witness. These are finite-tree tests made **independently** of the later decisions on the path. For each finite value fix one actual witness.

At each rail v at most \(o(m_v)\) stations have \(r(y)\le A m_v\). Use their fixed witnesses on that one rail: heights give cutoffs \(b_i\le AKm_v\), and the fixed shifts are at most \(b_i/K\). The witnesses are private off the common label because their child branches start at different positions. The [single-rail count](rail_tree.md#1-a-single-short-carrier-with-small-extra-costs) applies. This estimate is uniform over the tree, since a sequence of violating rails would itself contradict that count. No union bound over the nodes occurs.

Discard those stations and the first \(c m_v/4\) units of each rail. At least \(c m_v/2\) stations remain for all sufficiently large K. The S move goes to the **last** remaining station. The R move goes to an earlier remaining station maximizing \(r(y)\), including infinity as necessary. Let \(T_v\) be that maximum. Thus if S is taken and \(T_v\le H\), there are at least \(c m_v/3\) different earlier stations having witnesses of height at most H. If R is taken then the move's own station has \(r(y)=T_v\). Each move follows the rail from its entrance to its station and then enters that child or stops at the terminal there.

Use §2 to choose a path until stopping. This is possible because the original tree is finite and no retained nonterminal node lacks its two moves. Suppose the selected terminal i has \(h=h_i\) and the total cost before it is **greater** than h. Take the smallest suffix of the path in **whole rail moves** whose traveled length is at least h. At every selected station in this suffix the remaining length after that station is less than h. Therefore its own r is at most h, since the ultimate terminal is itself a witness. In particular **each** visited rail in this suffix has \(A m_v<h\) by the initial removal.

Let H be the smallest dyadic number at least h. On this suffix every R move has \(T_v\le h\le H\). Write l for the traveled length and \(L=\sum m_v\) there. We have
\[
                 h\le l\le h+h/A,\qquad l\le L\le 4l/c,\qquad H<2h.
\]
The smallest suffix includes at least one rail, so \(l\ge cK^{20}/4\). By (2), at least \(L/2\) of the rail mass is on S moves with \(T_v\le H\).

On the single traveled path of this suffix take all earlier retained stations on those S moves. They lie at distinct positions strictly between the ends of their traveled portions. Their number is at least \(cL/6\). Use the witness fixed at each such station. Every witness lies in a branch **off** the traveled path there. The branches do not intersect one another or that path again. All shifts are at most \(b_j/K\), and
\[
                          b_j\le KH\le2Kl .
\]
The single-rail count on the **concatenated** route contradicts this many witnesses. If \(l<K^{20}\) use the upper size parameter \(\lceil4l/c\rceil\) instead, still of order l. Every comparison uses two terminal arms and their unique tree path only. The eventual chosen terminal is used to certify the bound on the r values, not as an extra passage on the cycle being tested.

Consequently the whole cost is at most h. All chosen stations now have \(r(y)\le h\) by the same argument. Since every traveled part has length at least \(c m_v/4\), this proves (1) and the final claim of §1.

## 4. Effect in the actual folded trees

In the [terminal forest application](rail_tree.md#3-effect-in-the-folded-systems) one can delete condition (2) of that note and the bounded-group condition of its §5 altogether. Use (1) here from each retained root. At the common entrance rail the exterior cost added to each tested prefix is at most its own height divided by K in the original b coordinates. All arms can therefore be counted in their common licensed bin exactly as before. In particular the [strict prefix deficit on smaller raw failures](rail_tree.md#4-descending-failures-at-a-fixed-depth) applies to **arbitrary finite mixed leaf depths**, with the indicated count pruning and fixed fractions.

The separate case of [repeated rails without a terminal supply](../astra63/unrestricted_rail_alternative.md#1-the-consequence) is different. A diverging number of available generations does not by itself supply terminal data at the bottom. The present result does not assume one can stop those trees at any chosen level and attach fictitious terminal choices.

## 5. Finite checks and formal counter bound

[Explicit traces and trees](check_free_depth.py) with [receipt](check_free_depth.txt) check counters on arbitrary subintervals, deliberately variable rail sizes, changes of threshold, a longer stress run and the actual minimum-height witness calculation in finite synthetic trees. They check arithmetic and branch privacy, without claiming that the synthetic data are ordinary terminal prices.

[RailCounters.lean](RailCounters.lean) and [its two-version receipt](check_rail_lean.txt) verify a base-four version of the counter proof, as follows. Take \(a=1024,\ A=a^2\). Round rail sizes down to powers of four p, so \(p\le m_v<4p\). Use heights \(D=a^2p\,4^j\) and limits \(a\,2^j\), \(j\ge0\), with the same finite cap convention. In the proof of §3 round h up to a power of **four** H instead, so \(H<4h\). On the resulting suffix \(p\le H/a^2\) and H is the k-th counter height at size \(p=(H/a^2)4^{-k}\).

* In each size class record the number of active indices \(D<T_v\), the reset bit and one triggering index if resetting. The active indices form an initial interval. The results `canChoose` and `subtrace` verify existence of a legal step and the restrictions on an arbitrary segment of that size class with no reset at H or higher. Each R move on our suffix has \(T_v\le H\), which supplies exactly that restriction.
* `classBound` shows that the number b of R moves and S moves with \(T_v>H\) in a trace of length n obeys \(ab\le2n+a^2 2^k+ak\). The contributions of successive size classes can be added with the actual \(m_v\) weights. `suffixBound` verifies that the entire exceptional weight is at most half the total, using \(\sum m_v\ge H/4\). Include empty size classes so the p's decrease by four.
* This gives the same path proof, changing the final bound \(2Kl\) on the earlier prices to \(4Kl\). The single-rail theorem permits either constant.

The Lean statements do not formalize tree geometry, the transfer to physical spectra or the asymptotic single-rail theorem.
