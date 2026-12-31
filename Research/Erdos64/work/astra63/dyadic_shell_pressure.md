# An analytic two-image estimate for exact cells of any bounded length

31 December 2026 UTC. Written replacement for [arm pressure §§3–5](arm_pressure.md#3-a-gain-at-length-three). It avoids the numerical certificate and the special length-three gain. The only bound on the individual cell lengths here is a **fixed** constant. The resulting variable fraction may depend on that constant. This does not by itself establish the other arm hypotheses at a different circumference cutoff.

## 1. What is counted at an exact cell

Use the path and power arms of [arm pressure §§1–2](arm_pressure.md#1-setting-and-conclusion), retaining the [three-way fusion](no_apex_branching.md#3-power-arms-with-multiplicity). Let P bound the lengths in each individual cell, including variable cells, taking \(P\ge4\). The exact cells have the series-parallel decomposition there. In an unused alternative of any parallel decision at least one endpoint offers a power arm avoiding the other endpoint. Each such arm meets a chosen route through the opposite alternative only at its own base. Internal bivalents that need a power arm have one. These facts, the private real attachments and dyadic exclusion are the required local hypotheses.

A mark in this argument is a choice of position i on a passage and an available power arm of price p. Call the mark small if \(p\le2P\), giving it weight one; otherwise give it weight \(1/2\). The two images are \(i+p\) and \(i-p\). At an exact cell of length d we can select a **single** list of marks with both of the following properties:
\[
           \text{weight}\ \ge(d+1)/2,\qquad
           \text{cardinality}\ \ge(d+3)/2.                     \tag{1}
\]
The plus images are distinct and so are the minus images. A mark may be witnessed on a different passage from another mark of this cell. This is permitted only after checking image distinctness for the alternatives. In comparisons with other cells the witnessing passage can be chosen individually. In particular no assertion of internally disjoint realization of this entire list is made.

We prove (1) inductively on the parallel parts. In one of the alternatives suppose there are a bare edges and k inner parallel parts of lengths \(d_j\), in series. Let b be the number of junctions of consecutive bare edges. They have private arms by bivalence. Combining the inductive lists and the b marks costs at least
\[
                (\sum_j d_j+k+b)/2=(d-a+k+b)/2
\]
in weight. At least \(a-k-1\) junctions are necessary if this bound is positive. All the images in this combined list are distinct in either direction. Two marks from separate series children can use their two actual witnesses together. Equal images would give a doubled power, including the case of a common site with equal cost. At such a common site the arms are in their separate child interiors, so the only possible doubled unit is already excluded. A bare-bare junction uses only its own private group.

Add a mark at one endpoint supplied by the unused alternative. Its images cannot duplicate a previous one by the same argument, since this mark is compatible separately with each previous mark. If \(k+b\ge a\), the added half unit suffices. Otherwise \(b=a-k-1\) and the traversed alternative begins and ends with bare edges: its k inner parallel parts separate \(k+1\) **nonempty** runs of bare edges. The needed extra weight is now one. If any alternative was not of this latter form, use that one for traversal instead. If some alternative can supply a small endpoint arm, leave it unused and take that arm. In the remaining case take two alternatives and one large endpoint arm in each, witnessed by traversing the other. Start with the internal list from the first traversed alternative. Neither additional image of either sign can equal an internal one. Different powers with the larger above \(2P\) differ by more than d, and no internal position on this traversal is at either endpoint. The two added placements have different images in each sign as well: if they have equal powers and use the same endpoint they make a physical dyadic using just the two disjoint unused-alternative arms. These two marks pay the needed unit. The argument also handles a branch consisting only of bare edges.

For cardinality, already just one additional endpoint gives
\[
                2\,\#\text{marks}-d\ge3k+2b-a+2\ge3 .
\]
Indeed if \(k=0\) the alternative has \(d=a\ge3\); otherwise use \(b\ge\max(0,a-k-1)\). This proves (1). The list size is bounded in terms of P since the expansion into the selected series children strictly decreases length, with at most two extra marks per parallel part.

## 2. The path quotas

Read a longest terminal passage of m base edges from its final mark back toward its entrance, as in [arm pressure §2](arm_pressure.md#2-placement-rules). Thus every selected power at i satisfies \(p\le i+1\). Select the marks above at all exact cells and one at every internal bridge-bridge joint. Different cells and the bridge joints have the required separate privacy. All plus images are distinct and all minus images are distinct. The number of marks at a position is bounded in terms of P.

Suppose there are \(v=o(m)\) variable cells on a sequence. For an interval of length t count s small marks and l large marks with positions there. Then
\[
                    2s+l\ge t-O_P(v+1),\qquad
                    s+l\ge (1/2+\delta)t-O_P(v+1),               \tag{2}
\]
where \(\delta=1/(P+1)\) suffices. Indeed each complete exact cell pays for its own length and one neighboring bridge by (1); the remaining bridge lengths are paid at consecutive bridge joints, since each such joint contributes weight at least \(1/2\) and cardinality one. The ends of the interval and variable cells cost only the displayed loss.

For every sufficiently large dyadic D, take the following images **in \([D,2D)\)**:
\[
          i+p\quad(p\le D/2),\qquad i-p+D\quad(p\le D/4).       \tag{3}
\]
There are at most D in total. A cross-sign collision would put the generating sites at separation \(D-p-p'\ge D/4>P\), allowing the two actual choices together, and would give a dyadic. Also a length t interval contains at most \(t/2+O_P(1)\) small marks. For that bound take both signs on just the small marks there with a fixed dyadic shift above \(16P\); all these images are in an interval of length \(t+O_P(1)\) and distinct by the same argument.

## 3. Payment over dyadic shells

Take many consecutive dyadic shells \([K,2K)\), with K running from \(K_0\) through \(K_1\), such that \(v+1=o(K_0)\), \(K_1=o(m)\) and \(K_1/K_0\to\infty\). For example use the middle third of the logarithmic range. Let J be the number of these shells. Sum (3) at \(K_0\le D\le 8K_1\), with weights \(1/D\). The right side is \(J+3\).

Here is the contribution of a mark in \([K,2K)\), initially allowing the upper shift D to grow without bound. Ignore the last coordinate of the shell to ensure \(p\le K\), since \(p\le i+1\). The plus image \(i+p\) is counted at its unique dyadic shell D, with weight at least \(1/(2K)\). Indeed this D is K or \(2K\), and \(i\ge p\) ensures \(p\le D/2\). The minus image is counted at **every** dyadic \(D>i-p\) with \(D\ge4p\). For \(p=K\) this gives total \(1/(2K)\) for the minus sign. For \(p\le K/2\) every \(D\ge 2K\) counts, giving at least \(1/K\) on that sign. For a small mark outside the last \(2P+1\) positions of the shell the plus weight is \(1/K\), since \(i+p<2K\).

Let \(s_K,l_K\) count the two types in this shell, and \(e_K\) count large marks there with \(p\le K/2\). The total payment is at least
\[
                     (2s_K+l_K+e_K/2)/K-O_P(1/K).
\]
Restriction to \(D\ge K_0\) costs nothing in this lower estimate, since only the plus shell and minus shells starting at \(2K\) or \(4K\) were used. Omitting \(D>8K_1\) loses \(O_P(1)\) **in all** by geometric summation and bounded multiplicity. By (2) we must therefore have, on all except \(o(J)\) shells,
\[
          2s_K+l_K=K+o(K),\qquad e_K=o(K),\qquad
                           s_K\le(1/2-\delta)K+o(K).             \tag{4}
\]
Indeed the first term normalized by K has lower bound \(1-o(1)\) uniformly, and the total of the nonnegative error terms is \(o(J)\). The last assertion subtracts the second quota of (2). Likewise on all but \(o(J)\) shifts D, (3) uses \(D-o(D)\) distinct positions. All these assertions can be made uniform by a slowly decreasing error cutoff.

Take D with this near equality and both shells at K equal to \(D/2,D\) satisfying (4). Consider the top half \([3D/2,2D)\). For the plus sign we need \(D\le i<2D\), and a large mark here has \(p\le D/2\) hence belongs to \(e_D\). For the minus sign \(D/2\le i<5D/4\), and a large mark with \(p\le D/4\) is in \(e_{D/2}\) or \(e_D\). Thus large marks contribute \(o(D)\). The small plus signs contribute at most \(D/4+O_P(1)\) by the small-mark bound on a length \(D/2+O_P(1)\) interval. The small minus signs contribute at most \(s_{D/2}+O_P(1)\). The total falls short of \(D/2\) by at least \(\delta D/2-o(D)\), a contradiction.

This establishes the positive variable-block fraction with no linear programming. The crucial distinction is the half weight for a large arm, charged even when its two images are on very different scales. The independent cardinality surplus rules out saturation. Subsequent use of [arm pressure §§6–8](arm_pressure.md#6-the-first-mark-is-much-closer-than-the-maximum) still requires its own hypotheses on finite groups and the accessibility of a varying outlet.
