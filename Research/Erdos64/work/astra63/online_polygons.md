# Choosing polygon turns to force a power on every long even return

30 December 2026 UTC. A finite theorem with explicit parameters. It uses actual disjoint cycles as regions. It needs no minimum-counterexample comparison, connectivity assumption or external interval estimate. The cycles can have different lengths of either parity. A path through the regions is built one contact at a time. There is no prescribed order on the links leaving them.

## 1. Statement

In a finite simple graph take disjoint cycles of lengths in \([b,B]\), with \(B\ge b\ge100\) integers. Use a nonempty family of links between **different** cycles. Each is a simple path of positive length at most \(1/32\) of the smaller end cycle's length. All open link interiors are pairwise disjoint and avoid the cycles. The links have distinct edges. One contact site may be used by many links. Other edges in the graph can be ignored. Put
\[
 L=1600B(1+\lceil\log_2 B\rceil),\qquad
                S_0=128L,\qquad Y=2S_0+3B .
\]

At a cycle C of length n consider arriving by any one of its links, at contact x. Put \(D=\lfloor n/6\rfloor\). Given any list of other cycles of **summed length** at most Y, consider the distances \(1\le d\le D\) from x along C for which at least one of the two sites at cyclic distance d has a link to a cycle outside that list. Suppose there are at least \(3D/4\) such different distances at every arrival and for every such list.

**Then the physical graph contains a simple cycle of length \(2^j\), \(j\ge2\).**

Equivalently, in a dyadic-free graph any such family of links has an arrival and a list of other cycles of summed length at most Y that block both departures at more than a quarter of these distances. This remains true after taking any nonempty subfamily of links.

For instance, suppose every cycle has links at all but at most H of its vertices, and every pair of cycles receives at most m links between them. It suffices that
\[
                     H + m\lfloor Y/b\rfloor\le b/16 .          \tag{1}
\]
Indeed a lost distance costs two unavailable sites, and \(D\ge n/7\). In a cubic graph with a spanning 2-factor of such cycles, H may count the vertices on each cycle whose remaining edge goes back to that same cycle. In particular at bounded length ratio and sufficiently large b the result permits multiplicity up to \(c b/\log b\) per cycle pair and a small fixed fraction of missing sites on **every** cycle. More generally the conclusion holds when \(m B\log(2B)\le c b^2\) for a sufficiently small absolute c and \(H\le b/32\).

## 2. An online integer choice with a length budget

Start with \(S=\{0\}\) and on each step replace S by \(S+\{0,h\}\), where h is chosen from a presented list. The list and a cost n in \([100,B]\) can depend arbitrarily on past choices. Each list lies in \([1,B]\) and includes at least \(3D/4\) distinct members of a progression of D terms where \(D\ge n/7\). Permit a progression of step one or one of step two consisting of **odd** integers. After steps of total cost at least L one can ensure
\[
                  S\bmod q=\mathbb Z/q\qquad(2\le q\le B).     \tag{2}
\]
In fact one can do this simultaneously for all q just by maintaining residue sets.

Fix q and let R be its current residue set of size s. For a shift h write \(f(h)=|(R+h)\setminus R|\). This function is symmetric in sign and subadditive by translation. Let \(\bar f\) be its mean over the indicated available progression members. For \(|j|\le\lfloor D/4\rfloor\), at least \(D/4\) ordered pairs of these members have index difference j, by intersection with a translate.
 Summing the triangle inequalities over these pairs gives \(f(aj)\le8\bar f\), with a the progression step.

Every residue is a sum of at most \(20B/n\) such shifts and at most one further available member. For step two and even q, if the target is odd first subtract a member with \(f(h)\le\bar f\). What remains, also in all other cases without this subtraction, has the form \(aj'\) modulo q for an integer of magnitude at most \(B/2\). Now \(\lfloor D/4\rfloor\ge D/5\) as \(D\ge15\). Split \(j'\) accordingly. The bound follows since \(\lceil 5B/(2D)\rceil\le20B/n\).

Averaging f over all residues therefore gives
\[
                  s(q-s)/q\le (200B/n)\bar f .
\]
Choosing uniformly within the presented members of the progression, the expected drop in \(1/s\) is at least
\[
       \mathbb E\,\frac{f(h)}{s(s+f(h))}
             \ge\frac{\bar f}{2s^2}
             \ge\frac{n}{400B}\left(\frac1s-\frac1q\right).
\]
At each step choose h at least as effective as the mean for the sum of the nonnegative potentials \(1/s-1/q\) over q. The initial sum is at most B. At cost L it is at most \(B\exp(-L/(400B))<B^{-2}\). Even one missing residue would cost at least \(1/(B(B-1))\). This proves (2).

### Filling the middle of an actual sum

Take positive integer gains at most B with total W at least \(10L\). Suppose two disjoint batches of these gains have subset sums satisfying (2), and each has summed gain at most \(2L\). Then every integer in
\[
                              [4L,W-4L]                         \tag{3}
\]
is a subset sum of the list.

Put one batch on each side. Each batch is missing at most \(2L\) integers from its own hull. A further gain h assigned on that side increases cardinality by at least h. Indeed translate the highest representative of each class modulo h by h. The residue property persists and the hull also grows by h.

Assign each new gain to the side with smaller current total. Each final total is at least \(4L\). In fact if their difference still exceeds B it must have been so throughout with fixed sign, leaving the larger total at most \(2L\), impossible. Each integer of (3) has at least \(4L+1\) representations between the two full integer hulls. At most \(4L\) can be lost. This is the [box argument](uneven_sumsets.md#an-uneven-sumset-test) with prescribed reserves.

## 3. Grow an ordered path

Use a path of **distinct** cycles in the graph of links. Begin with any link. At each further transition take a departure from the incoming cycle of length n at one of the available distances d in §1, using only a link to a new cycle. The continuation argument in §5 verifies that the list suffices, with the previous choices made by the rule below.

The two arcs on this cycle have lengths d and \(n-d\), giving an optional gain
\[
                            g=n-2d\ge 2n/3 .
\]
In the subsequence of even cycles record \(h=g/2\). In the subsequence of odd cycles record \(h=g\). In either subsequence the possible h have the form in §2, of step one for even cycles and step two on odd integers for odd cycles. The cost of this step is n. Follow the choice rule of §2 in each subsequence separately, resetting that procedure whenever the corresponding cumulative cost reaches L. Each finished batch has cost at least L and at most \(L+B\le2L\). Choosing d also fixes one actual outgoing link at that distance. The eventual arc choices are still free.

## 4. A long section of internal turns

Consider a simple circuit of links consisting of a consecutive path section whose **internal turns already chosen** have summed cycle lengths \(S\ge S_0\), with up to three additional sites, called corners, where the turns can be arbitrary. Every visited cycle is different. Suppose there is a lift of even length. We show that there is a lift of dyadic length.

Initially use short arcs at the internal turns. If a corner has distinct contacts on an odd cycle, we can choose its arc to fix the parity. Otherwise, if parity needs to change, reverse the choice on one internal odd cycle. Wherever the two corner contacts coincide always use the trivial passage. Fix the corners and that one possible internal change. Write v for the even price obtained. Then
\[
                         v\le S/6+(S+3B)/32+4B\le S/4+5B .
\]
There is one link per visited cycle, its cost at most that of its departing cycle divided by 32. The three corner costs and one changed internal price are covered by \(4B\).

At least half the cost S belongs to one of the two subsequences, in which the section is consecutive. Even ignoring a partial batch at either end and one batch hit by the possible parity change, there are at least two full batches inside it, since \(S/2\ge64L\) and each batch costs at most \(2L\). Use those two batches as reserves. There are two cases.

* If these are odd cycles, use **all** unfixed gains g without division. Set \(e=1\).
* If these are even cycles, set \(e=2\). Pair the remaining odd cycles arbitrarily, retaining one unpaired short arc as fixed if necessary. Take one gain \((g_1+g_2)/2\) for each pair, with the two arcs changed together. Take \(g/2\) for each unfixed even cycle. This does not alter the two selected reserves.

In both cases each numerical gain is at most B, the two reserves obey (2) and each has summed gain at most \(2L\). The total W on this list satisfies
\[
                          eW\ge 2(S-2B)/3,\qquad W\ge10L .
\]
By (3) all even prices in \([v+4eL,v+eW-4eL]\) occur. The upper end is at least twice the lower since \(eW\ge v+24L\) using \(S\ge128L\) and \(B\le L\). This supplies a power of two of size at least four. Each visited cycle uses one arc or a single vertex, the open links are disjoint, and no cycle of the family is visited twice. Thus every price used is that of a simple physical cycle.

## 5. At most two short parts of the path can receive returns

Assume no dyadic cycle exists. Number the current path sites \(0,\ldots,t\), with cycle lengths \(n_i\). Give each contact the parity bit of its index from an arbitrary origin in a fixed cyclic orientation of its cycle. Label a link by the sum modulo two of its length and the bits at its two ends. Any simple circuit with label sum zero has an even physical lift. On an even cycle either arc has the parity of the two contact bits added. On an odd cycle with different contacts one arc has that parity, and equal contacts always have bit sum zero.

Suppose the terminal site t has links to distinct earlier sites \(i<j\) with
\[
                \sum_{i<a<j} n_a\ge S_0,\qquad
                \sum_{j<a<t} n_a\ge S_0 .
\]
Use these two links and the path. The two suffix circuits and the middle circuit between i and j closed through t have label sums adding to zero modulo two by edge cancellation. At least one circuit has label sum zero, even if the two extra links use the same physical socket at t. Each of the three has the required internal cost and at most three remaining corners. Section 4 gives a physical dyadic, impossible.

The receiving sites j with less than \(S_0\) internal suffix cost have total length at most \(S_0+B\), by taking the earliest. Those farther back have total length at most \(S_0+2B\), using their first and last. Thus the whole set costs at most Y. Excluding it still supplies the distances in §1, so the path can always be extended to a new site. This contradicts finiteness.

## 6. Scope and checks

This is a local condition on departure distances. When many links return to very few cycles, or links are absent for long stretches, it may fail. It does not assert that any minimum-degree-three graph has this structure. A useful special case is a bank of vertex-disjoint physical links between cycle members of a packing, even when the original graph has no spanning factor.

[Finite controls](check_online_polygons.py) and [receipt](check_online_polygons.txt) exercise the simultaneous residue choices in both parities, arithmetic filling and physical parity lift. The graph theorem is written and does not rely on the tests.
