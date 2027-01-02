# The physical path lower bound in the ratio of volume to actual losses

2 January 2027 UTC. One can remove the dependence on \(\log z\) in the exponent of [the path-volume estimate](radial_path_volume.md). Two short cuts are used. First put **all** repeated entrances on the projection's label list, after bounding the number of different entrances. Then perform the volume recursion on all components of one history at once. Only two different sorts of history step are needed. The coefficient paid for a large exterior is linear even with unbounded degrees there.

## 1. Statement and application to a physical cut

Use the same assumptions. Let G be a simple dyadic-free graph of order \(n\le 2N\), under the strict one-defect comparison below N, and let nonempty S contain every vertex below degree three. Suppose every simple path in \(G-S\) has at most L edges, increasing L to two. Then
\[
                \boxed{\quad n\ \le\ |S|\,
                    \exp\big(O(L^{2/3}\ln^{1/3}(2L))\big).\quad}        \tag{1}
\]
There is no hypothesis on lengths of paths *through* S. In particular if an open region U with full stars in the ambient graph has z original low sites in U and exterior vertex set B, then some simple path entirely in U has length
\[
           \gtrsim \frac{\ln^{3/2} t}{\sqrt{\ln\ln t}},
              \qquad t=|U|/(1+z+|B|)\to\infty .                       \tag{2}
\]
Apply (1) on U with all its actual exterior contacts restored, taking S equal to B together with those z lows, padding by one site if needed. One may use any larger deletion set in place of S with the corresponding denominator. The original low sites charged in S are avoided on the path found this way. Thus a graph minimizing at either order and with longest simple path L has the vertex expansion lower
\[
                      \alpha(G)\ \ge\
                       \exp\big(-O(1+L^{2/3}\ln^{1/3}(2L))\big)
\]
using connectedness to absorb the at most one low site and any padding for a proper side. This is not an absolute ceiling. At bounded losses it recovers a power of the logarithm of order for L.

## 2. Blocks across many components

Keep G fixed. At each stage use \(S'\supseteq S\), size s, and any collection of components of \(G-S'\) with one entrance x in each. Use the block convention and component bound \(O(s)\) of [the physical proof §2](radial_path_volume.md#2-counting-components-and-large-blocks). The following estimates concern this **entire collection**.

### A linear charge for heavy blocks

The total number of heavy blocks is \(O(sL\ln^2(2L))\). Indeed at all minimal heavy blocks put aside open sides of order at least \(N/4\), at most eight. If \(s\ge N/4\) the order bound suffices directly. Pick one remaining side per different entrance u. Their closed sides are disjoint. The same projection as in the physical proof charges the number of different u by \(O(s\ln(2L))\). Here the power-path cutoff is \(L+2\), since these paths have just two named endpoints and their open parts avoid S. If the enlarged label list consisting of \(S'\) and all these u has order at least \(N/2\), then \(n=O(s\ln(2L))\) and the desired bound follows. Otherwise identify the actual incident labels from this enlarged list **at each side separately**. The open side sees no other exits and sends at least three edges into \(S'\) alone. Its strict comparison therefore supplies a duplicate or an actual power passage between two different labels. The open parts are mutually disjoint even at repeated entrances, now themselves labels. Projection pays \(O(s\ln^2(2L))\) such sides. Each heavy block lies over one of these or an omitted side at depth through L.

### Simultaneous small blocks

For any list of b different blocks of circumference below t the sum of their orders is at most
\[
                                C^t(s+b).                           \tag{3}
\]
Include bridges. Charge every block's entrance once. Remaining nonentrance lists are disjoint. Add all b entrances to a temporary cut. This may remove other nonentrance sites too, at cost b in total. The remaining portions of different listed blocks cannot communicate outside the cut. Indeed passing between them in the block tree uses the entrance of at least one of them. No external excursion away from one block can join two different sites of it. Thus in the treedepth argument of [the small-block proof](radial_path_volume.md#3-two-cost-thresholds-for-one-path), the **sum** of the component counts in all remaining listed blocks is always at most a constant times the present cut size. At each of t rounds delete a minimum-depth site per nonempty component using the original elimination forests. The temporary cut grows by a bounded factor in each round, proving (3). None of these payments is inherited.

## 3. The first blocks reaching their thresholds

Use \(3\le q\le r\le L+3\). Call a heavy block large if its circumference reaches q and a light block large if it reaches r. In each rooted component stop on **all first large blocks**. These chosen blocks have pairwise disjoint open sides. Write \(A=(2L)^{C_0}\) with an absolute exponent, increasing it a bounded number of times.

* At most \(s A\) chosen blocks are heavy. All preceding heavy blocks are small and together have at most \(s A C^q\) sites by §2.
* Before a chosen block, a maximal light side must start at x or at a site of one of those small heavy blocks. Put all those sites and entrance x's aside temporarily. Each such side remains a whole component, since no heavy site is inside it, and its only possible contact in its old component was its attaching site. Hence there are \(O(s A C^q)\) such light sides, **without a second factor s**. Each contains at most \(6L\) blocks by the leaf argument of the physical proof. In particular the total number of first large light blocks is at most \(s A C^q\) after increasing the exponent. So is the total number of preceding light blocks, also counting small blocks on branches that never reach a large one.
* By (3) for the remaining earlier light blocks at threshold r, everything outside the open sides of the selected blocks has order at most \(s A C^{q+r}\). This includes x's and branches stopping for lack of large blocks. In these bounds the absolute base C can be increased.

For a history maintain in each component a simple path in \(G-S\) to its x with all earlier sites already in \(S'\). Initially take all components, \(S'=S\) and the trivial paths. These paths are individual certificates. Their earlier portions can meet each other.

Make two child histories, one for each type of selected block, omitting empty histories. In each child add to \(S'\) the following **only for its own type**. For each selected D of this type add a path from the old x to D's entrance u outside its open side, and the cycle and first-hit approaches F inside D at the appropriate threshold. These are the same [long extensions](radial_path_volume.md#3-two-cost-thresholds-for-one-path). Their cost per D is \(O(L)\) sites. Different paths before u may overlap. A path from x to a different selected entrance cannot enter an open selected side because it would have to leave through the same site. Thus the child cuts have orders through \(s A\) and \(s A C^q\), respectively.

In each selected open side charge all deleted sites and those in F, and also the sites of the x-to-u path if not previously charged. The total charge is still covered by \(s A C^{q+r}\). Keep every remaining component in that side. It is an **entire** component for this child cut, since its original entrance u has been deleted even when two selected blocks shared u. Every such component has a neighbor in \(F-u\). For a component meeting the surviving block, use the two different contacts of the block remainder to F. Otherwise a descendant attached at a deleted nonentrance site of D can be reached through that very site. The original x-to-u path and those for other choices removed no site of this open side. Hence each retained component receives the required extension by at least \(q/2\) or \(r/2\) edges, ending at its first site. The new path is simple and all prior sites lie in the child cut. It avoids the initial S. No bridge between different selected subtrees has been postulated.

## 4. Sum by histories

A history has at most \(2L/q\) heavy and \(2L/r\) light extensions by following just one certified final path. Thus there are at most \(2^{O(1+L/q)}\) different histories, each using a cut of order through
\[
                       |S| A^{O(L/q)}C^{O(qL/r)} .
\]
Every original vertex outside S is covered by the charge at some history. Sum those bounds to obtain
\[
             \ln(n/|S|)\ll (1+L/q)\ln(2L)+(1+L/r)q+r .
\]
The optimized choices from [the first calculation](radial_path_volume.md#3-two-cost-thresholds-for-one-path), now at \(\ln(2L)\) in place of \(\ln k\), prove (1). To invert take \(L\le\ln^2 t\), the complementary case being immediate.

At maximum degree \(\Delta\) one may instead count all maximal light sides directly. A side with an edge to \(S'\) costs one of the \(s\Delta\) incidences. All other such sides together number at most four by the strict test. With (3), take **one threshold** q for all first large blocks and use the same history argument. It gives
\[
         \ln(n/|S|)\ll T+\sqrt{LT},\qquad T=\ln(2+L+\Delta).
\]
Here use \(q=\lceil\sqrt{LT}\rceil+2\) at \(T<L\) and \(q=L+2\) otherwise. It suffices to bound the degree of sites of S **into** the retained region and degrees of the region's sites. No restriction on incidences elsewhere is needed.

[Finite controls](radial_relative_volume_check.py) and [receipt](radial_relative_volume_check.txt) test the shared cut lists, history charges and selection of the entering site. The comparison and treedepth inputs are those of the written argument.
