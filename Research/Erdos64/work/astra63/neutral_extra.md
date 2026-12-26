# An extra short run at a nearly neutral rank

Use the physical geometry of [the neutral weave](neutral_weave.md) on an optimal packing A, and the same full finite comparisons at N in the contrary unbounded sequence. This note does not assume that a step f on each main rung divides two. All graphs are simple and dyadics start at four.

## Statement

Let P be dyadic tending to infinity, \(L=\log_2(2P)\), and use distinct matched tips x,w on A, each pair on one actual packing path. Each rung has a main x,w price in \([P,2P)\) and prices at a fixed positive difference f. For all these prices p require
\[
             P\le s=\operatorname{dist}_A(x,w)\le 3P,\qquad
                       0\le s-p\le 3P/L^{1000}.                 \tag{1}
\]
Paths avoid A internally. Assume the following resources.

* At each rank there is a module with a successful fold, as in [physical folded poles](folded_spacers.md#physical-reading-for-private-records). The spare has accesses of length \(O(P)\) from either x or w. They meet the module only at the spare. The module has two distinct actual labels on A. From either tip to either label through this module there is a price at least P. The maximum through price of its folded pole has logarithm \(O(L^3)\).
* There is an extra physical path family **just from w** to a site d on A, with f consecutive prices costing \(O(P)\). The d sites are separate from all main tips but need not be private.

All accesses and passages used here miss A internally. Entire supports are disjoint off A between records. No compatibility between options in the same record is required. All module labels are separate from all main tips and may repeat.

**Claim.** There are fewer than \(m/L^7\) such records eventually, with m the packing order. The extra run can be in a different branch from either main price. The proof is a written implication under the stated comparisons.

## A connector with bounded gaps

Order the two disjoint rail bins X,Y of a ladder along one path as
\[
                       x_1<\cdots<x_n<w_n<\cdots<w_1 .
\]
Their diameters are at most \(P/128\). Put
\[
           r=\lfloor P/L^{80}\rfloor,\qquad H=\lceil P^2/L^{90}\rceil .
\]
Given two sites on either rail with at least \(8r\) strictly intervening rungs, there are simple paths between them with successive price gaps at most f in a set with minimum \(o(H)\) and maximum \(\gg H\), in fact maximum at least \(c rP\). Only the given rail segment and the opposite rail between the extreme used ranks are needed on A.

Here are the changes in [the moving-crossing calculation](neutral_weave.md#an-interval-on-one-parity). Reverse the path and exchange the rails if necessary. Keep r rungs and pair consecutive ranks. Crossing into Y and back on pair \(i<j\) at the lower prices of their f choices gives gain
\[
            h_{ij}=2(w_i-x_j)-(s_i-p_i)-(s_j-p_j).
\]
The mixed spans decrease by at least two per pair and lie between P and \(3P\). Use the first \(u=2\lfloor P/(2L^{105})\rfloor\) rungs in pairs with their switches. This gives a grid of width \(uf\) at cost \(O(uP)\). In the next \(\lfloor r/8\rfloor\) pairs at most \(O(P/u)\) successive jumps in h exceed \(u/10\) in magnitude since the two shortfall terms are \(o(u)\). Thus some consecutive list has length \(\gtrsim ru/P\). In it take \(2v\) pairs for \(v=\lfloor P/L^{200}\rfloor\). Move exactly v selections from the last v to the first v one vacancy at a time as in that calculation. The extreme totals differ by at least \(v^2\), since the shortfalls are \(o(v)\). The hulls of the step-f grids overlap throughout, hence the union has gaps at most f and width \(\gg P\). The starting cost is \(O(P+uP+vP)=o(H)\). The remaining pairs extend the width to at least \(crP\) using their positive \(O(P)\) gains. We only need overlapping hulls here, never agreement of residues.

Consequently a compatible external run of f consecutive prices of cost \(O(P)\) fills **every integer** in \([H,C_*H]\) for any fixed \(C_*>1\), even with \(O(P)\) further fixed edges.

## Preparing the lists and the two expensive ends

Suppose the bound fails. Orienting all packing paths or reversing them, retain at least half with x before w. Use bins of \(P/128\) sites along A. There are \(O(m/P)\), by optimality applied to a main interior. Each bin has \(O(1)\) possible opposite bins by (1). Take a matching of bin pairs keeping a constant fraction of the ranks, for example greedily by decreasing multiplicity. On each pair the two tip orders are opposite by the [single reversal](fan_scales.md#separating-close-tips) with the actual main prices. We call the x rail X and the w rail Y. Split by the following three cases of the extra destination d, keeping a fixed fraction overall.

1. d is in X.
2. d is on the same path as w and at distance at most \(T=P/L^{35}\) from w, outside X.
3. All other d.

Before further thinning in each case, the number of **different module labels** is \(O(m/P)\). To check this for both labels use either choice at all ranks, then the other choices. Remove the first and last rung of every list, costing \(O(m/P)\) labels. On the rest take one representative per distinct label and apply [the six-terminal forest](r1.md#a-six-terminal-switch-for-repeated-physical-contacts-on-a), using the removed extremes as spare rungs if necessary. The module arms have prices at least P, so their labels are outside their own two bins. The forest takes no menu as input. There are still at least \(m/L^8\) records in the retained case for large P.

For cases 1 and 2 use the [cap comparison](neutral_weave.md#giving-both-ends-the-same-power) with H here in place of its scale. That is, fix a finite folded pole along the sequence and let d' and b' be its terminal extremes. Connect the spare and folded label of the rank by \(\lceil5H/(1+d')\rceil\) copies in series with unit joins, including both ends. The minimum-degree comparison forces a dyadic around the ring. Thus the module supplies an actual arm of price
\[
                  Q_i-t_i,\qquad 5H\le t_i\le C_0 H
\]
from its spare to one of its two labels, with \(C_0\) constant. Every \(\log_2 Q_i\) is \(O(L^3)\). Thin to a common Q at cost \(O(L^3)\). Independently color the original bins so both rails of every kept rank avoid the chosen module labels of **every** kept rank, at constant total loss. There remain at least \(m/L^{12}\) ranks. Divide each ladder into groups of \(\lfloor P/L^{22}\rfloor\) consecutive retained ranks. Incomplete groups cost \(O(m/L^{22})\). Thus we have \(\gtrsim mL^{10}/P\) disjoint groups. Each group will give a path of price \(2Q\) between different chosen labels, with its interior missing all chosen labels and the interiors of the other groups.

## Corrections in either rail

Fix the middle rank i of such a group and the two extreme ranks j,k with \(j<i<k\).

**Case 1.** Its d is strictly between \(x_{i-1}\) and \(x_{i+1}\) in this group. Compare the extra d,w passage with the main rung of each neighbor. The neighbor's price alone exceeds the two within-bin gaps, so reversal is forced. The tips are different. Join \(x_j\) to \(d_i\) on X with the bounded-gap connector above, using just rungs of ranks strictly between j and \(i-1\). Now take the extra run from \(d_i\) to \(w_i\), then Y to \(w_k\). The Y portions of the connector have ranks before i and avoid this last segment. The complete path has all prices in \([H,C_*H]\) for any fixed \(C_*>1\).

**Case 2.** Here \(d_i\) is strictly between \(w_j,w_k\) and even lies in the middle half of the group in rank position, allowing rounding. Indeed \(T=o(P/L^{22})\), and distinct w tips are at least one site apart. Starting at \(w_j\), use the bounded-gap connector on Y to the first of \(d_i,w_i\) encountered in the direction of \(w_k\), using just ranks in the first quarter strictly after j. Take the extra run between these two sites in the required direction, then go straight to \(w_k\). Again the entire price interval is available. In neither case do we use a main rung of a rank that contributes its module or its extra run.

Take \(C_*>2C_0\). Append the accesses and arms at j,k. The required inner price is \(t_j+t_k\) less the two access costs, within the interval since \(P=o(H)\). This gives \(2Q\) exactly. The two chosen labels cannot agree in a dyadic-free graph. All rail portions stay within the group on their respective rails. Consequently these openings can be projected on the \(O(m/P)\) chosen label sites. At a common power the projection is simple and dyadic-free, hence has linearly many edges by the order comparison. This contradicts the group count.

## A correction in a different bin

In case 3 there is no need for the cap comparison. Leave every X bin in the matching whole. Divide all other original bins, including the Y bins, into subbins of \(\lfloor T/4\rfloor\) sites, with short last pieces allowed. The total number of resulting bins is \(O(m L^{35}/P)\). In each record X, the subbin of w and the bin of d are distinct. Color so the first two have one color and the third a second color, retaining a constant fraction. Now the d turns avoid **all** retained X bins and all the retained w subbins.

Within each ladder split by w subbin, and divide the remaining lists into consecutive groups of \(\lfloor P/L^{65}\rfloor\) ranks. There are \(O(m L^{35}/P)\) lists since the original rail pairs form a matching. Thus short remainders lose \(O(m/L^{30})\) ranks. There are at least \(mL^{55}/P\) whole groups eventually. On each use the two extreme w sites as ends, the bounded-gap connector on Y with the opposite X rail free, and both extra arms to their d sites. The connector uses only the w subbin on Y and the X interval of that group. The extra run at one end suffices, at total extra cost \(O(P)\). We can realize every price in \([H,4H]\) from one d site to the other.

Make one edge per group on the bins of the d sites. Even a loop or two parallel edges give a simple physical cycle after taking actual turns there, allowing a zero turn at coincident sites. On any simple logical cycle all connector choices are independent. End turns cost \(O(P)=o(H)\) per group, so the total price interval contains a dyadic. Thus the multigraph is a forest. Its order contradicts the number of groups. This finishes the proof.

All three cases use the extra path at just the one permitted tip w, even when d is the same site for many ranks. The claim needs an actual run at cost \(O(P)\) and (1) on the main rungs. [Route checks](check_neutral_extra.py) · [receipt](check_neutral_extra.txt). No formal graph proof is asserted.
