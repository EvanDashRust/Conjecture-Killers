# Squared logarithm in the volume-to-boundary ratio

2 January 2027 UTC. This removes the restriction on the size of the initial loss set from [SquareLog](SquareLog.md). The proof uses [JointBlockCount](JointBlockCount.md) to pay for small blocks at once. Its other ingredients are the finite comparisons and structural graph theorems there and in SquareLog. In particular the estimate here is independent of any upper bound for the longest path in terms of graph order.

## 1. The bound

Let X be any simple finite dyadic-free graph of order \(n\le2N\), using the numerical one-defect comparison **strictly** below N, with \(N=\infty\) allowed. Let S be a nonempty set of s sites including every site below degree three in X. If every simple path in \(X-S\) has length at most \(L\ge3\) in edges, then
\[
                       \boxed{\quad n\le s\exp(C\sqrt L).\quad}      \tag{1}
\]
C is absolute. In particular there is a path entirely off S of length \(\gtrsim \ln^2(n/s)\) when the ratio grows. The upper bound uses no price incident to S except in an individual comparison, and has no factor for the total degrees at S.

We use the simultaneous cut scheme of [Mabel radial_branch_volume §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/radial_branch_volume.md#5-one-threshold-with-linear-loss-cost). In its proof, simply increasing the cutoff would leave an excessive treedepth term. Here we can take
\[
                            r=\lceil\sqrt L\,\ln(2L)\rceil+1
\]
throughout. We also use the improved strict three-loss order in [SquareLog §3](SquareLog.md#3-from-a-logical-node-to-a-whole-physical-graph-with-at-most-three-losses). That result needed only the polynomial-parameter calculation of LocalBlockCount at individual logical openings. There is no invocation of the desired linear loss bound in that calculation.

## 2. One step on the actual components

Start at \(S_0=S\). Maintain a common cut \(S_i\) of size \(s_i\) and a sublist of whole components of \(X-S_i\). Each has a designated entrance with a simple path in \(X-S\) ending at that entrance, otherwise entirely in \(S_i\). Use every component and trivial paths at the start. Following [the linear charge of radial_relative_volume](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/radial_relative_volume.md#2-blocks-across-many-components), root the block trees at these entrances. There are \(s_i L^{O(1)}\) heavy blocks in all, with at least three edges from their nonentrance descendant sides to \(S_i\). Here and below fixed constants in the power notation are absolute.

A maximal light side has at most two such edges, and only its entrance as another possible contact. When its open order is below \(N/2\), include those at most three contacts and all edges meeting the open set. Every open star is full. The graph is connected, strict for large N, and all its free paths cost through \(3L+4\) by splitting at its at most two \(S_i\) contacts. Its order is at most \(\exp(O(\sqrt L))\) by SquareLog §3. At most four maximal light sides reach order \(N/2\). They have at most \(6L\) blocks apiece by the leaf and depth test of SquareLog §4. With N infinite all sides are in the first group. Include all blocks of the second group as candidates along with the heavy blocks. No numerical comparison uses a whole large-order side.

On each branch of each rooted tree take the first candidate of circumference at least r. The selected blocks have disjoint open descendant sides. There are at most \(s_i L^{O(1)}\) of them. All candidate blocks earlier than a stop or on branches reaching no stop have circumference below r. By JointBlockCount (2) the sum of their orders is at most \(s_i\exp(O(\sqrt L))\), with the current cut used just once. Include the original component entrances at the same cost. Every maximal light side in the first group outside the selected open sides attaches at one of these sites, so temporarily deleting their union shows that the **total number** of these light sides is also \(s_i\exp(O(\sqrt L))\). Each survives as a whole component off that temporary cut. Use their individual volume bound above. Thus the total volume outside the selected open sides costs at most \(s_i\exp(O(\sqrt L))\). Do not carry this temporary cut forward.

At each selected block add the entrance access, a cycle of length at least r and the two first approaches to that cycle to the next common cut. This is the same actual system as in ForkVolume §2. Its order is \(O(L)\) per selected block. The paths to selected entrances may intersect, but cannot enter any of the selected open sides. The resulting cut therefore has
\[
                              s_{i+1}\le s_i L^{O(1)} .           \tag{2}
\]
Inside a selected open side keep all the remaining components. Each is a whole component of the new deletion since its entrance was deleted. At a remaining piece of the block, two different contacts in the system give one other than its entrance. At a side attached to a removed nonentrance site use that site. Thus each new entrance is reachable by an extension of at least \(r/2\) edges on its own saved path, retaining the earlier part without repetition. All the altered pieces of the extension except for the new entrance are in the new cut. The paths witnessing different entrances need not coexist as a linkage.

## 3. Sum and applications

There are at most \(1+2L/r\) stages, since each continuing path is simple in \(X-S\). The vertices paid before the next stage, including the removed sites, cost through \(s_i\exp(O(\sqrt L))\). With (2), summation gives
\[
       \ln(n/s)\le O\big(\sqrt L+(1+L/r)\ln(2L)\big)=O(\sqrt L),
\]
as claimed. A completely removed graph and bounded N satisfy (1) directly.

For a nonempty open region U in a physical graph of this order, let Z cover its actual sites below degree three in the ambient graph. Restore all true outside neighbors and edges incident to U. Use \(S=Z\cup\partial U\), padding by one site if empty. There is a path **inside U**, missing all designated losses, of length at least
\[
                c_0\ln^2\!\left(\frac{|U|}{1+|Z|+|\partial U|}\right)
\]
when the ratio is sufficiently large. Arbitrarily high multiplicity at a single deleted vertex costs one. At a connected minimum with at most one low site this gives \(\alpha(X)\ge\exp(-O(\sqrt L))\) for the exterior vertex expansion through half the order. Indeed any nonempty proper U has a nonempty boundary, absorbing the single defect and any padding.

There is also a simultaneous packing bound. Greedily take disjoint paths of exactly t edges off S until impossible, with \(t\ge3\). Put all their sites into the cut at once and apply (1) to the rest. The number q selected satisfies
\[
                     q\ge \frac{n\exp(-C\sqrt t)-s}{t+1}.
\]
For \(s\le n^{1-\epsilon}\) and \(t=o(\ln^2 n)\) tending to infinity this is at least \(n^{1-o(1)}\). No claim that many of these paths lie on one cycle is implicit. This addresses an unrestricted concentration of the lost stars, but still leaves subpower longest paths and does not prove a finite order ceiling.
