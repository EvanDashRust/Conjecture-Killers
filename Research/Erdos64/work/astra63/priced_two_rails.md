# Two rail length counts with physical prices and trees

The starting point is [Chen, Hao and Shan, *Hamiltonian graphs have linearly many cycle lengths*, arXiv:2612.39949v1](https://arxiv.org/pdf/2612.39949), in particular their Lemmas 2.1, 3.1 and 3.2 and their independent sumset method. Their theorem concerns unit chords. The common price here need not be one. In the second version even the interiors of the rungs need not be private. We give the argument because the zero and negative exchanges and the same-tree choices need separate checks.

## Two statements

Use disjoint paths X and Y with a specified end on each. A record has one site on each path. All X sites of the records are distinct. There are n records. Allow either of the following models.

* **Uniform.** Each record is realized by a path of the same positive integer length p. All interiors are disjoint from one another and from the two rails. Set b equal to zero.
* **Grouped.** For every used site y on Y there is a tree with y and the corresponding X sites as distinct leaves. These are all the contacts with the rails. Use disjoint trees for different y. Between any two of its X leaves the tree distance is at most their separation along X. Set b equal to the number of trees.

Paths may use actual tree routes including ones between two X sites. In the grouped case write \(p_e\) for the tree length between the two specified leaves of record e. For records i,j with the same y,
\[
       |p_i-p_j|\le |x_i-x_j|-2                              \tag{1}
\]
in X coordinates, by the two pendant edges. The same bound on absolute difference applies to distances from any third leaf in that tree.

Write k for the number of distinct lengths of simple paths between the specified ends in this system. For \(n\ge1\), in both cases
\[
       k\ge \rho n\,n^{-\nu},\qquad
       \rho=10^{-30},\qquad \nu=2(b/n)^{1/32}.               \tag{2}
\]
Thus in the uniform case this is a linear **ordinary** count with an absolute constant independent of p. In the grouped case it gives
\[
                 n=O(k+b\log^{32}(2n)).                       \tag{3}
\]
Indeed if \(b/n\le\log^{-32}(2n)\), the extra factor in (2) is at least \(\exp(-2)\). The loss term cannot simply be omitted for arbitrary prices, by [the nested example](linear_signed_count.md#Scope).

## Order tools

Orient X from its specified end. Let \(\eta=10^{-3}\). If some y supports at least \(\eta n\) records we are done by the paths using just one such record. Their lengths strictly increase along X by (1) or constancy. Otherwise orient Y so there are four sets \(F_1,\ldots,F_4\), each of size at least \(\eta n\), whose smallest containing sections on the two rails are pairwise disjoint in this order. Call this order parallel.

Here and below we use the endpoint lemmas of Chen, Hao and Shan on **records**, forgetting physical prices. To recall the first calculation, partition each rail greedily at incident counts \(n/20\), with a possible short final part. There are at most 21 parts on either side, each seeing at most \(.051n\) records. Part pairs with at least \(\eta n\) records support at least \(.559n\) in total. Nine parts cannot cover them. A matching of ten by the bipartite matching theorem and a monotone subsequence of four give the assertion.

The second order tool on a set of N records gives parallel blocks, each with an anchor f at one extreme of X and the opposite extreme of Y, and a set T of remaining records. Ties with the anchor at Y are allowed. If the number of blocks is t, then
\[
                       N\le t+4\sum |T|.                       \tag{4}
\]
For completeness, rank by X and by Y, breaking Y ties in reverse X order. Let d be the largest absolute rank displacement. If zero, take singleton blocks. Otherwise reverse both orders if necessary so a maximizer f has ranks \(a,a+d\). At least d records have X rank above a and Y rank below \(a+d\). Take d of these with f. They all have X ranks at most \(a+2d\) and Y ranks at least \(a+1-d\). Recurse on ranks on X strictly below \(a-2d\) and strictly above \(a+2d\). The displacement bound separates both Y ranges as required. At most \(4d+1\) records have been paid for by the new block. This proves (4) by induction.

## Common arithmetic and the induction

Use induction on n. The case \(\nu\ge1\) is immediate. Otherwise \(b<2^{-32}n\), including zero. Assume for contradiction \(k<\rho n\, n^{-\nu}\). In particular \(k<\rho n\). Record coordinates \((i,j)\) are measured from the first sites in the chosen orders, and write \(p_e=p\) in the uniform case.

Two independent choices of lengths A and B will be connected by fixed rail segments to form simple paths. We will have
\[
 |A|\ge10^{-5}\rho n\, n^{-(10^5)^{1/32}\nu},
 \qquad |2B-B|\ge10^{-6}n .                                 \tag{5}
\]
Since a translate of \(A+B\) is attainable, [Plünnecke–Ruzsa, Theorem 1.2](https://arxiv.org/pdf/1101.3507#page=2) gives
\[
                        k^3\ge |A|^2|2B-B|.
\]
This contradicts the assumption, using \(2(10^5)^{1/32}<3\) and \(\rho<10^{-16}\). Only A and B are used physically.

### Specified end last on Y

For A use all routes across the first set from the first X site to the last Y site of its sections. The induction hypothesis gives at least \(\rho\eta n\,n^{-\eta^{-1/32}\nu}\) choices. Indeed its number of groups is at most b. The routes can use just the minimal trees on their retained leaves. For B go along Y through the remaining sets, from the first Y site of the second to the last of the fourth, using rungs as desired inside these sections. These paths concatenate by fixed rail segments with the prescribed ends. All varying supports lie in separate sets of rail sections and use distinct groups. This applies also to switches within a single X section.

Apply (4) in \(F_3\). If there are t blocks, take triples of successive anchors. On X the detour over any two of a triple in order adds
\[
                   p_e+p_{e'}+(j'-j)-(i'-i).
\]
Some pair gives a nonzero value. Otherwise adding the two consecutive equalities and subtracting the outer one would give zero twice the middle price. The options work independently for different triples. Use \(F_2,F_4\) to pass from Y to X before them and back afterwards. Thus \(k\ge1+\lfloor t/3\rfloor\) by integer addition, and \(t<3\rho n\).

Keep the odd or even blocks with at least half the T mass, then omit empty T. In each block take two families U,V of path lengths. Reverse both local orders, and the paths afterwards, when necessary, so f goes from X coordinate zero to Y coordinate q, the last Y coordinate. Let the last X coordinate be r. A moving record e has coordinates \(i>0,j\le q\).

* For U go from first X to last X, either straight or from the anchor X end to the moving X end via the two records and the Y interval, then forward on X. At a repeated Y end in the grouped case use the direct tree path between the X leaves instead. This avoids reusing any part of a tree.
* For V go from first X to last Y via e, or use f alone.

It suffices to use in T whichever of the equal-Y and different-Y parts is larger. For different Y the corresponding difference of U and V is \(p_f+r-2i\), hence distinct. For equal Y and private interiors it is the same. For equal Y in the grouped case it is
\[
                 p_f+r-2i-2h_i ,
\]
where \(h_i\) is the common initial length of the two tree paths from y before their branch. The change in h between two moving leaves is at most their tree distance minus two. Indeed the branch points on the fixed y-to-anchor path are projections, and if different, their separating section lies between the two interior neighbors of the moving leaves. This proves strict decrease for increasing i.

Even with just one retained e, \(U-V\) has at least two choices. In the equal-Y case V already varies by (1) or the fixed price. In the different-Y case a failure would give both \(i+p_e+q-j=p_f\) and \(p_f+p_e+q-j=i\), impossible. Hence
\[
                         |U-V|-1\ge |T|/4 .
\]
In each family separately connect the chosen paths in order. To change lanes use one fixed record in an intervening unselected block or in \(F_2,F_4\) at the extremes. Between consecutive selected blocks there is always such a block. Rail positions advance between the blocks and no tree used for a connector meets a chosen block. Thus \(B-B\) contains a translate of the sum of the differences \(U-V\). This gives (5) by (4), since \(|2B-B|\ge|B-B|\).

### Specified end first on Y

This time A consists of total lengths of two disjoint paths through the first set, from the two initial sites to the two final sites in either bijection. B is the set of paths joining the first X and first Y sites of the remaining three sets. Join the two exits of A to the two entries of B by the fixed intervening rails. This creates a single simple path with the original ends in either bijection, even when a rail section is a single site. All variable tree supports are again disjoint across the two parts.

First bound \(2B-B\) directly. The one-record lengths in \(F_3\) are \(i+j+p_e\) up to a fixed translation. Scan \(F_3\) in X order. If e at \((i,j)\) has a preceding record f at \((a,c)\) of strictly greater Y coordinate, use an earlier maximizer of that coordinate. A fixed later closing record in \(F_4\) allows the linkage of the two forward rails to be exchanged at f,e before closing. Omit the X and Y intervals between the two ends and use the records crosswise. This is simple since \(a<i,\ c>j\), and the two records have different Y sites. Its length in B is a fixed price minus
\[
                        D=i-a+c-j-p_f-p_e.
\]
Adding the two one-record lengths and subtracting this length gives, up to a fixed additive constant, \(2(i+c)\). These answers strictly increase. No restriction on the sign of D is needed.

The remaining weak prefix maxima are nondecreasing in Y. In the uniform model their one-record lengths are strictly increasing, so there are at most k. In the grouped model partition them by equal Y. Within one part go from the earliest X leaf through its tree to a later leaf and return to X there. The price savings strictly increase by (1) applied to distances from the earliest leaf. Different parts have disjoint X intervals and trees and these substitutions work independently before the fixed closing record. A part of size s gives at least \(s-2\) excess choices. Thus there are at most \(k+2b\) remaining records. This proves the second part of (5).

For A apply (4) to \(F_1\). In the uniform case \(t\le k\) by the one-record choices on the parallel anchors. In the grouped case \(t\le b\) since the blocks use distinct Y sites. Discard from T all records tied with the anchor at Y. In the uniform case these cost at most k by their one-record lengths, increasing within each tied class as well as across the blocks. In the grouped case they cost at most \(k+t\), by the preceding tree argument with the tied anchor included and a later fixed closure. Each remaining record interlaces its anchor. Write D for the exchange saving of that pair, with the earlier X end first in the formula above. Discard all records with \(D=0\). In the uniform model these give distinct one-record lengths in a block since \(i-j\) is fixed there, and also across the parallel blocks. There are at most k. In the grouped model for each Y site there is at most one zero, by (1) as the moving X coordinate varies on one side of the anchor. The cost is at most b.

The remaining T sizes total at least \(10^{-4}n\) by (4) and the bounds on k,b. Omit empty T and shrink each remaining block to the surviving records and its anchor. Only rail edges are needed in the new gaps. Each block offers at least two disjoint-linkage totals by its nonzero exchange. It also offers at least the inductive path count on T. Use the anchor as one whole route and an arbitrary route across T between the other two extremes. All records of T are strictly on the opposite side of the anchor on each rail. The two paths are disjoint, including the interiors of the trees, since T misses the anchor's Y site. If \(b>0\), discard blocks with more than \(10^5 b |T|/n\) groups within T. At most \(10^{-5}n\) records are lost since the group counts add to at most b. If \(b=0\) keep all the blocks. For the retained blocks the induced exponent in (2) is at most \((10^5)^{1/32}\nu\). Each inductive call is smaller and each block contributes at least half the inductive count in excess of one. Concatenating independently along both rails, possibly swapping lanes each time, proves the first part of (5).

This completes both cases and the induction. The two-rail statement is a written deduction, with the source of the order method indicated above. It makes no assertion that arbitrary positive prices on private rungs force a linear bound.
