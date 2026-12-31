# Arbitrary reference paths and tripods with all three prices changed

31 December 2026 UTC. This removes the orientation of the three changes in [tripod normalization](tripod_normalization.md). It uses [the absolute local measure](arbitrary_power_matching.md#2-charging-local-replacements-of-both-signs). The result does not require power prices or a graph-order comparison.

## 1. Theorem

Let P be an arbitrary simple path, and take n vertex-disjoint subdivided tripods whose three leaves are on P and whose other vertices are off P. Every one of the three leaf pairs of each tripod must have a tree distance **different** from its span on P. Then the number of simple P-end prices in the union, minus one, is \(\Omega(n)\).

It suffices to prove the divisor estimate below in every nonempty subfamily. At a cut, every straddling tripod has two feet on one side and one on the other. The two same-side feet have the required nonzero change, so [the two-rail count for arbitrary tripods](tripod_rails.md#arbitrarily-weighted-tripods-between-rails) gives a linear price count in all straddlers, separating the two orientations. The [median and residue induction](power_ear_count.md#the-two-halves) applies with one middle foot marked per tripod. It needs a diameter divided by the gcd, since we can translate local savings sets to minimum zero before using the sum estimates. The gcd is unchanged, the original set containing zero. Subfamilies separated at the cut after omitting straddlers are physically independent.

In such a nonempty family write K for the **signed** savings of actual traversals from P, including zero. That is, each saving is the old length minus one actual path length. Write M for their diameter and g for their gcd. We prove \(n=O(M/g)\). All local savings belong to K by fixing the rest of P. On a tripod with ordered tips \(a<b<c\) and arm lengths \(x,y,z\) respectively, write \(u,v,w\) for the savings across \(ab,bc,ac\). Then \(w=u+v+2y\), so \(g\mid 2y\). For two strictly interlacing spans from different tripods the reversal gives \(g\mid2l\), l the positive overlap, by subtracting its saving from the two individual ones.

## 2. Short gaps

A gap means an adjacent span of the three tips on P. Any gap of length below \(g/2\) cannot interlace any leaf-pair span of another tripod by the preceding divisibility. Thus if it contains one tip of another tripod in its open interior it contains all three tips there.

First look at tripods with both gaps short. Their full spans form a laminar family: any other tripod meeting the interior with a tip lies in just one of the two open gaps. Form the inclusion forest among these full spans. At every node with at most one child select a gap not containing any proper descendant. This is possible since the single child and all its descendants lie in the same open gap. The selected gaps are pairwise disjoint. We selected at least half the nodes, by counting branching nodes against leaves. Each change is nonzero and divisible by g, and all choices compose. The sum of absolute changes is at most M by the diameter of the resulting sum of two-point menus. Thus at most \(2M/g\) tripods were in this class.

Among tripods with just one short gap all such gaps have disjoint closed spans. Indeed an intersection would require strict nesting by distinct tips. All the tips of the smaller owner would then lie inside the larger short gap, impossible since one of its own gaps has length at least \(g/2\). The same diameter argument costs \(M/g\) in this class. These tests require no bound on any individual arm length.

## 3. The remaining normalization

Let t remain, both gaps at each at least \(g/2\). Keep their ordered middle tips B as the list of positions for all remaining rank comparisons. Two such tips at separation less than \(g/2\) would give strictly crossing adjacent spans (the earlier one's right and the later one's left), impossible. Thus B has spacing at least \(g/2\).

For a closed interval I put \(r(I)=|I\cap B|\). Take the cumulative measure \(\mu\) of [the arbitrary power proof](arbitrary_power_matching.md#2-charging-local-replacements-of-both-signs) using the full family. A local traversal may use any tripod route between two of its tips in I, irrespective of the location of the third. In combining local choices on disjoint intervals the same tripod cannot be needed twice, as that would require four tips. Therefore
\[
           \mu(P)\le M/g,\qquad
           |\text{any local saving on } I|\le g\mu(I).          \tag{1}
\]
For \(\epsilon=10^{-6}\) mark as bad a middle b having any interval I containing b with \(\mu(I)>\epsilon r(I)\). At most \(2M/(\epsilon g)\) middles are bad by a depth-two subcover.

For a good b write \(L=r([a,b]), R=r([b,c])\); each is at least \(1/\epsilon\) by (1) and the nonzero changes. Test \(L\le R\), reflecting to treat the other orientation. Let D be the dyadic floor of R and \(D_0=2^{18}\). Thus \(D_0\le D\le t\). The absolute values of u,v,w are at most \(4\epsilon Dg\).

Use bins of \(D/256\) middle ranks. In a bin take good \(b_i<b_j\) of this orientation and scale. Any interlacing between one pair span from i and one from j has twice its overlap at most \(16\epsilon Dg\): their full hulls meet, the union has rank at most \(8D\), and we use (1) on the reversal as well as on the single substitutions. Consequently \(c_i>c_j\), since otherwise the overlap of the right spans has rank at least \(D-D/256\), with the spacing already proved.

When both left ranks are at least \(D/64\), the segment \([a_j,b_i]\) has rank at least \(D/64-D/256\). If \(a_i<a_j\) the two left spans interlace with at least this overlap. If \(a_j<a_i\), the two full spans interlace with an overlap including \([b_i,b_j]\) and extending at least through \(c_j\). Both contradict the same bound. Thus at most one such balanced middle of this scale and orientation is in any bin.

Consider therefore \(L<D/64\). We use [the earlier sweep over left ranks](tripod_normalization.md#charging-mergers-over-all-scales), with the following sign check. Suppose earlier spans of rank at most \(D/32\), all in different tripods other than i,j, connect \(b_i,b_j\) in their union on the line. Take a shortest chain. Its rank hull is shorter than D by the bin size and the two possible end overruns. Its final right end lies before \(c_j\). The sum of the absolute savings of the helpers is at most \(2\epsilon Dg\), by (1) on each, the depth-two bound on the chain and the good tip in its hull. The [nested-return switch](tripod_normalization.md#a-chain-through-two-nested-returns) is a genuine local passage whose **signed** saving is
\[
                    v_i+v_j+\sum_{\rm helpers}s_e-2(c_j-b_i).
\]
Its entire interval has fewer than \(9D\) ranks, so its absolute saving is at most \(9\epsilon Dg\). Thus \(2(c_j-b_i)\le19\epsilon Dg\), contradicting the lower bound \((D-1)g\) from spacing. This is the only additional charge needed in that switch.

For completeness split candidates by the dyadic floor E of L. At this E discard those with no later candidate of this E within \(E/2\) middle ranks, at most \(1+2t/E\le3t/E\). Every survivor i has a later witness whose left span covers \(b_i\) and has rank below \(2E\le D/32\). Independently color the candidates red or blue, keeping red survivors having a designated blue witness, at least one quarter in a suitable coloring.

Run six sweeps by \(\log_2D\bmod6\). At each increasing scale D insert all not yet considered blue left spans of rank at most \(D/32\). All previously processed red right spans have rank below \(D/32\) as well. The kept red middles at this scale lie in the current union. In each bin they lie in distinct components by the switch calculation. Insert all their right spans. The earliest in a bin covers all its tested middles, so each middle beyond the first closes a different previously open gap. This holds over all bins. In each sweep at most \(t/D_0\) components can be born, since each birth covers \(D_0\) untouched ranks. There are at most \(514t/D_0\) bins summed over scales. Hence there are at most \(514t/D_0\) balanced middles, \(6t/D_0\) discarded at their left scale, and \(4(514+6)t/D_0\) other unbalanced good ones in this orientation. Even after doubling this is less than \(t/2\), proving the divisor estimate by the bound on bad middles.

The result is for separate tripods. No simultaneous passage in two overlapping tripods has been charged.
