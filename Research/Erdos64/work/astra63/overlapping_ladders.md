# Overlapping rail intervals and repeated aggregation

The [pooled calculation](pooled_ladders.md) extends to rails that overlap arbitrarily between ladders. Distinct tips and disjoint off-path supports are still required. Intervals can be much longer than an individual rung, and a ladder may have arbitrarily more ranks than its rung prices. This is a written obstruction using actual paths, not a proof that the quotient is dense.

## Order lemma with local conflicts

Take a finite simple graph of minimum degree at least \(32k,\ k\ge512\). For each edge offer \(q=2^{22}\) choices. Each choice specifies a closed subinterval of a linear order at each endpoint. At either endpoint the q intervals of **one edge** are disjoint. Different incident edges can have overlapping intervals. Give each choice one position in its interval, all positions at a vertex distinct.

There is a simple cycle of length \(l>k\) and one choice per edge on it such that at least \(l/64\) edges have both these properties.

* The edge's position is later than the other cycle position at both endpoints, or earlier at both.
* At each endpoint the two used intervals are disjoint.

Use the q-fold multigraph and the stack and sign states of [ordered turns](ordered_turn_fraction.md), ordering by the positions. A turn is conflicting when its two intervals intersect. Among the \(d^2\) ordered incidence pairs at any site of multidegree d, at most \(2d^2/q\) conflict. Indeed between two lists of q disjoint intervals each intersection contains the later left endpoint, and either left endpoint belongs to at most one interval of the other list.

On an l-edge walk let g count equality-good strictly internal edges and b the conflicting turns. Tilt its old weight by \(5^{-g+2b}\). As in the sign proof the norm of one transition after the first is at most
\[
             (1+1/5)/\sqrt2+25\sqrt{2/q}<0.87 .
\]
In detail the first term is the sum of the bounds for the two possible decision blocks, with good weighted \(1/5\). For the bad block at a vertex each input sign selects one triangle, and the other selects the complementary triangle. The two triangles' **individual** Frobenius norms are at most \(\sqrt{1/q}\) by symmetry of conflict. The same holds for the good block with factor \(1/5\). Thus the increase is at most \(24(1+1/5)/\sqrt q\le25\sqrt{2/q}\). The sign permutations preserve these bounds. The first turn can instead use both initial channels without decision costs as in the original proof. Its norm costs at most an absolute constant. Hence the tilted weight sum is \(O(|E|q\,0.87^{l-2})\) with E the original simple edge set.

The stack lower bound for **untilted** weight is \(2|E|q(31/32)^{l-1}\) since the concentration condition holds. Cutting a simple cycle costs at most four in g and adds at most two newly counted conflicting turns across the two resulting lists. Therefore the old score \(g-2b\) is at most the sum of the two new scores plus eight. The treatment of temporary ties in the old proof works here, using the actual intervals for conflicts. If no recorded cycle has score at least its length divided by 64, then on each permitted walk of sufficiently large length the score is at most \(l/64+8l/(k+1)+|V|<l/25\). This contradicts the weight estimates since \(0.87\cdot5^{1/25}<31/32\). On a cycle each conflict spoils at most two good edges, proving the claim.

## Application at an arbitrary bin size

Keep the paths and rung conditions of the pooled theorem, in particular the bounded menus of width K and the maxima in \([D,2D]\). Replace the size and rail conditions by these, with \(R\ge R_0(K)\) an integer.
\[
 H\le RD/4096,\qquad \text{at least }16qR
              \text{ ranks per occupied pair.}
\]
Each rung joins the two bins of its pair, each of diameter at most H. In each occupied unordered pair of **distinct** bins there is a ladder of the indicated size with the two orders opposite. All rung tips are distinct globally and all interiors are off the packing and private. No disjointness of intervening rail intervals is required.

**Claim.** The number of occupied bin pairs is at most
\[
              O_K\big((1+D/R)\#\text{bins}\big).                \tag{1}
\]
For each pair thin by the two bits in the pooled proof, leaving at least \(4qR\) ranks. Use q disjoint successive blocks of \(4R\) ranks as the choices, on both rails. Trim to the intervals between extreme tips. Give each choice a reference rung, say its last, with its two tips as reference positions. First filter logical edges by the same parity bits b on the maxima as before. An edge retains **all** its choices or none. Peel to apply the conflict lemma for \(k=\max(512,\lceil C_K D/R\rceil)\) if the bound fails.

On the resulting simple cycle, every edge not counted among the indicated good edges uses only the maximum of its reference rung. Every counted edge can use its whole selected block. Indeed at either adjacent bin its interval is disjoint from the neighboring chosen interval. In a bin with overlapping intervals **both** use single reference tips and do not use any further portion of the bin. In each bin just connect the selected facing ends (or reference tips) by the intervening segment, which is disjoint from all selected internal passages except at its ends. This uses that the logical cycle is simple.

To bound the jump when more rungs are used, pair successive ranks within a good block, saving the last reference rung. Keep those pairs whose two within-rail gaps are each at most D. At most \(2H/D\) candidate pairs fail, by disjointness of the gaps. Keep \(\lfloor R/2\rfloor\) surviving pairs. From the appropriate side, namely the rail whose rank 1 tip faces the neighbor, start at the first rank, advance on that rail, insert any prefix of the retained pairs in order and exit by the last reference rung. A pair replaces the corresponding gap on the starting rail by its two rungs and the other gap. Distinct replacements never overlap and a new pair at maxima changes total cost by an even amount of absolute value at most \(5D\). This holds even if the approach along the starting rail skips large gaps or unused ranks. The first chosen pair need not use the first rank. At the other rail the reference tip faces the neighbor because of equality of the two order bits.

The pooled grid proof now applies unchanged with u the even rounding down of \(R/100\). The gap and all rail sections used inside each bin are disjoint in edges, including detours on the other rail, so their aggregate cost is at most H per bin. In particular the start costs at most \(l(2H+2D)+2guD\) with g the number of used good blocks, since the starting rail can now cost H. Its end reaches at least \(g(R-2-u)D\). Here \(g\ge l/64\) and \(gu\) is large enough for the grid width to exceed \(10D\). The latter bound on attainable prices exceeds twice the former for sufficiently large R. This proves (1).

## Growth from scale to scale

For an optimal packing, the opposite-order assertion for distinct ladders in a fixed pair still works whenever their two rail intervals are disjoint on each side and each has at least \(16qR\) ranks in the present bins. For the reversal use opposite extreme ranks on the two rails of each ladder, retaining a last rung and a largest even prefix, at maxima. The two paths each gain more than H. They need not have any prescribed parity in this order comparison. Thus the two rank orders must be opposite.

In particular take nested equal-size bin partitions, doubling the bin size. Use \(R(H)=\lceil 4096H/D\rceil\) and start where \(R(H)\ge R_0(K)\). Maintain a single reversed ladder for each surviving bin pair of width H (here H denotes the allowed number of sites). When passing to \(2H\), set aside pairs whose two bins fall together. Among the others retain for merging only child pairs with at least \(16qR(2H)\) ranks. They combine, with a short trim, into a single reversed ladder per parent pair, even when two child pairs share a child bin.

More precisely, before merging, trim the first and last \(2R(2H)\) ranks of **each** of the child ladders. An increasing pair from different trimmed children, one tip on each side in increasing order, would give a reversal. Use an outer portion of the first ladder and of the second in the shared bin, on the sides away from the two tips' intervening gap. These are disjoint subladders of at least \(2R(2H)\) ranks with the same increasing group order. Their other rail intervals are disjoint automatically. The two outer-extreme traversals above each have cost greater than \(2H\), contradicting optimality. If neither bin is shared the same comparison uses the full child ladders. Two different children cannot share both bins. Thus after the trimming the order of all surviving ranks reverses, and all their menus stay physical.

At each level reapply (1) to the pairs still having at least \(16qR(H)\) ranks at that level. One can discard the other pairs immediately or charge them at the next merge using the count at the preceding level. For example, maintain only ladders above the indicated threshold at each level. Merging costs at most
\[
        O_K\big((1+D/R(H))\,R(H)\#\text{bins at level H}\big)
\]
ranks apart from those set aside on passage to one bin. This includes a possible discard after merging, charged to a contributing child. At \(H\ge D^2\) and \(O(m/H)\) bins this is \(O_K(m/D)\) **per level**. A sum over arbitrarily many scales is not justified by that bound alone. This is an interscale concentration statement, not an exclusion of long nested ladders or a dyadic criterion for the remaining same-bin returns.
