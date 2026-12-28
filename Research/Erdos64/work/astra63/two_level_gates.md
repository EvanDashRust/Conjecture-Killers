# Two refinements give distant genuine exits

Use a finite [ordinary full body X below N](all_terminal_trees.md), with its real low core at cutoff L and gap G. Assume that for every smaller ordinary two-terminal block used below the actual through menu plus two ordinary leads contains a full integer interval \([\ell,2\ell+1]\). In particular this is licensed at a least-order failed singleton if it has this gap. It is a stronger assumption on smaller blocks than merely testing the chains of the first level.

**Finite result under the cited comparison inputs.** There is an explicit absolute constant A such that, if \(G>AL\), one of the exterior components encountered at levels zero, one or two has a genuine central nonbridge block in which two real exit sites are at intrinsic distance at least \(G/A\). The block on the last two levels may have been exposed only by the refinements defined below. The exits in the conclusion are real contact directions in that component. No direction to an artificial leaf alone qualifies.

The argument, with [the count and the constants](refined_exits.md), uses at most two refinements of a low hull. The outlet distances are in actual unit graphs. They are not assertions about distances in the whole ambient graph. The count also gives a lower bound on the sum of the arities of the blocks with far exits, on this same construction.

The short paths used to take a hull must come from a **family** of exit pairs. A gap at one pair, as in [the first exit alternative](central_exit_gap.md), need not include every other exit in its low hull. We obtain simultaneous tests with a prescribed common endpoint when it is necessary for simplicity. Three successive levels of short passages would allow two separate neighboring sums of large intervals and then a third sum, which is arithmetically impossible.

## Data at any level

A chamber has a connected physical base S and outside regions Y. At level zero S is the given low core and Y runs through its exterior components. At later levels S will be a low hull inside one real central block B and Y the components off that hull in B. Keep Y, its contacts in S and only the edges incident to Y. Each has at least two distinct real contacts by 2-connectivity of the host B (or X at level zero), and each real contact becomes a leaf of the vertex-block incidence tree spanned by the contacts. A level may have extra **boundary sites** in the open regions. Every vertex in Y outside these sites has full physical degree at least three there, counting edges to the real contacts. Each boundary site is kept as a terminal of the incidence tree by adding a distinct formal leaf adjacent to it. Do this once per site. A formal leaf has no price and will never be used for a circuit. Its site represents a genuine outside direction lost at an earlier tree cut. At level zero there are no such leaves.

First take the minimal subtree joining the real contacts alone, then include also the paths to the formal leaves. Every physical block node is in the real subtree already. A branch missing all real contacts away from its one attachment would be disconnected from the connected base by deleting that site, contrary to 2-connectivity of the real host. Extra boundary labels are used to keep track of possible deficiencies in a block. Call a nonbridge block central for bookkeeping if it has at least three directions in the augmented subtree, and **genuine** if it already has at least three in the real subtree. Every exit of a genuine block means an incidence on that real subtree unless specified otherwise. Every nonbridge block with just two directions in the augmented subtree has both route sites bivalent in it, since a larger degree at either of them with all remaining sites full would violate N. Its other sites have full stars, since an extra incidence to any other block or an extra site leaf would give another direction. Use precisely its actual two-terminal interval hypothesis. Such a block is smaller than X by [the physical reduction](all_terminal_trees.md#the-real-trees), and at positive levels the enclosing block already omits some site of X.

Use the [alternating tree](central_diameter.md#the-representation-and-the-comparison-used), keeping the real leaves, all sites of degree at least three, all incidence sites of central blocks, and every site carrying a formal leaf. For counting regard a formal leaf edge as a formal step. A nonempty chain of noncentral blocks compressed between kept sites uses either its real unit edge or an independent interval \([\ell,2\ell+1]\), by the three-unit reserve for constituents. Two bare bridges at a suppressed joint are still impossible. A central exit is a real vertex of its physical block. A direction ending at an inherited boundary site is counted, since the real lost stars at such sites cannot be treated as full internal degrees. No contacts are inferred by identifying different physical vertices.

We perform the depth and incidence-cost cuts of [the count](refined_exits.md) separately at each level. At levels zero and one, after the specified deletions, retain the minimal subtrees spanning at least two surviving **real** contact leaves per piece. Ignore the rest, retaining a mark at each lost attachment. An active central block is a block node on one of these subtrees. Its accessible exits are the incident sites on that subtree. There are at least two. The remaining actual vertices of this block, including accessible exits and incident sites off the selected subtree, are kept inside the block for now. A missing exit site is marked. Inside the next chamber, use as additional boundary sites any inherited marked sites that are off the new base. This accounts for all loss of full degree there. There is no need to regard a site of the current base as a new formal leaf.

Take \(R=10^9\) as in the count. Every path of a kept tree uses at most \(2R+1\) block nodes. At each level the cuts specified above include all central blocks having only two real directions, and the genuine ones with an exit pair at distance above D, where \(D\ge L\). These costs are included in the count. Consequently all central turns used on the retained paths between real contacts are between real exits at distance at most D. Write \(K=(2R+2)D,\ H_0=10K,\ H_1=100K\), and suppose \(G>10^6 K\). All real contact-to-contact passages with open interior in a region have length at least G initially.

## The available pairs, including a contact inside a block

At any level where proper passages have minimum at least \(G/3\), a retained central block can contain at most one real contact. Otherwise a short path inside it between two such exits, split at consecutive real contacts if needed, gives a forbidden proper passage. The argument only needs this assertion after deleting the exceptional blocks.

For an active central block B at level zero or one let Z be its accessible exits. If there is a real contact k of the current base in B, it belongs to Z, since its leaf is adjacent to B and the block survived on a subtree joining real leaves. Use only pairs \(k,z\) with \(z\in Z-k\). Otherwise use all distinct pairs of Z. Call these the tested pairs. This restriction avoids an unlicensed visit to a third real contact when a returning path in the base is used.

Fix a tested pair x,y. Reach real contacts by following the two respective outward tree directions, choosing any one leaf in each. For every other center met take a shortest passage between its indicated exits. On each nonbare chain take its full chosen interval. **Stop at the first real contact on each side**, including one met inside a different central block on a shortest turn, or at x or y itself. The resulting tips u,v are distinct, since the open branches are disjoint in the tree of blocks. These truncations cannot cut a variable transit in its interior. The open flanks avoid the entire current base, and avoid B except at x,y. Any real contact in B is already a tested endpoint, by the choice of pair. Hence any simple x,y path in B between these flanks gives a proper u,v passage. The possible fixed price outside B on the flanks is at most K, including all bare edges and shortest partial turns. The variable terms sum to an interval
\[
                       [a_i,2a_i+c_i]
\]
at level i, with \(c_i\) the number of variable terms, one per chosen nonbare chain. This sum is independent of the traversal in B. Taking a shortest x,y path shows
\[
             a_i\ge G_i-K-D ,
\]
where \(G_i\) is the proper minimum lower bound in the chamber. In particular the list is nonempty. Closing through any shortest u,v path of the base gives a real simple cycle for each choice. Store these two ends and the actual selected flanks, separately for each tested pair.


## Simultaneous low hull inside a block

At level zero take \(G_0=G\). At level one we will have \(G_1=G/2\). The current base diameter is at most D initially and at most \(2H_0\) at level one. Thus adding a shortest base return to the flanks in the preceding construction gives a fixed cost M of at most \(2K\) or \(K+2H_0\), respectively. Write d for the shortest x,y price inside B. It is at most D. The interval
\[
              [a_i+M+d,\ 2a_i+c_i+M+d]
\]
lies between consecutive powers P and \(2P\). In particular
\[
          0<P-a_i<M+d,\qquad 2P\ge2a_i+c_i+M+d+1 .
\]
Every other x,y price b in B gives the same type of cycle. At the same band it satisfies \(b<M+2D\), hence \(b\le H_i\). In a later band it satisfies
\[
                  b\ge2P-a_i-M+1\ge a_i+c_i+d+2 .
\]
There is no earlier band since \(b\ge d\). In particular no tested pair has a length strictly between \(H_i\) and \(G_i-K-D\).

Take as the next base \(S_B\) the union of **all** paths of length at most \(H_i\) in B on the tested pairs. It is connected and contains every accessible exit. Its diameter is at most \(2H_i\). With the common k, go towards k on both witnesses. Without it, each site is within \(H_i/2\) of a witness end and any two ends have a shortest connection of length at most D inside the base.

For any two distinct sites u,v of \(S_B\) there are disjoint flanks to the two ends of some tested pair x,y, running within \(S_B\) at total cost at most \(H_i\). If a common witness contains both sites, use its outer parts. Otherwise take a witness through each, and send half a unit each way to its two ends from the corresponding site. Every vertex has load at most one since neither source is on the other's path. The total cost is at most \(H_i\). Integral minimum-cost flow with vertex capacities one and terminal capacities one gives disjoint paths of no larger total length. In the anchored case **require one unit at k**, as already achieved by the fractional flow. A source at a target permits a trivial flank. The two distinct ends therefore always form a tested pair.

Any missing edge of B between u and v would extend by these flanks to a tested path of length at most \(H_i+1\), hence already included by the gap. Thus \(S_B\) is induced in B. An actual proper passage between two contacts of an off-base component also extends by these flanks. Since such a path is not included, the proper price must be at least
\[
                         G_i-K-D-H_i .
\]
This is at least \(G/2\) after the first step and \(G/3\) after the second. This simultaneous construction does not infer that all exits lie on a short path for **one** fixed pair.

## Why there cannot be a third shallow passage

After the second step form the same augmented trees and make the depth cut, without needing to refine again. If a surviving part contains two real contacts of one region, take their tree path. Choose shortest turns through the central blocks, and use every nonbare chain interval independently. If a further base contact is hit in a central block, restrict to a portion between consecutive real contacts. The fixed part still costs at most K and no variable transit was cut. Its proper passage between sites \(u_2,v_2\) of \(S_{B_1}\) realizes
\[
                [a_2,2a_2+c_2] + \text{fixed cost}
\]
where \(a_2\ge G/3-K\), and \(B_1\) is the level-one central block that was last refined.

In \(S_{B_1}\) connect \(u_2,v_2\) by the disjoint flanks to a tested pair \(x_1,y_1\) at cost at most \(H_1\). Recall its stored level-one flanks to the two tips \(u_1,v_1\) in \(S_{B_0}\), giving the interval based at \(a_1\). Use the disjoint-flank property at those tips in \(S_{B_0}\) to reach a tested level-zero pair \(x_0,y_0\) at cost at most \(H_0\), and take its stored flanks to the original S giving the interval based at \(a_0\). All choices at each step use the indicated pair's own stored flanks. Open flanks are disjoint from the inside block and the relevant parent base. Consequently we have all of the following genuine cycle tests, performed separately.

* Each individual interval uses a shortest inner turn when needed and a shortest return in its own base.
* Intervals 0 and 1 can be combined by the disjoint \(S_{B_0}\) flanks, using a shortest \(x_1,y_1\) turn and the original S return. Likewise intervals 1 and 2 combine via the \(S_{B_1}\) flanks with a shortest \(u_1,v_1\) return in \(S_{B_0}\).
* All three combine via both pairs of disjoint flanks, returning in S.

In each case the total fixed cost t is at most \(300K\), using the stated base diameters and flank lengths. The tested interval has lower end \(\sum a_i+t\) and upper end \(2\sum a_i+\sum c_i+t\). Hence its preceding power differs from \(\sum a_i\) by a positive amount less than \(300K\), or the test is already impossible. Write \(P_i\) for the individual powers, all greater than \(G/4\). Each tested two-term sum \(P_0+P_1\) and \(P_1+P_2\) is within \(900K\) of a power. A sum of two different powers has distance at least the smaller from every power. Thus all three powers are equal. Their sum has distance at least this common power from every power, whereas the three-term test puts it within \(1200K\), impossible.

So no surviving level-two tree piece contains two real contacts. This depth bound uses actual nested passages and a separate pairwise test for each of the two consecutive ancestor choices. The argument never assumes additivity of a power when changing gates.

[The final count](refined_exits.md#end-of-the-count) converts this obstruction into the stated distance assertion. The [review and controls](refined_exits.md#review-and-receipts) document which parts have been tested independently.
