# Geodesic contacts in one tree and a count with long bivalent chains

31 December 2026 UTC. Two independent length-counting statements. The first counts actual prices in a graph with bivalent subdivisions of unrestricted lengths. The second uses signs in the count on a shortest rail. It does not use a multiplicity bound on any vertex of the tree.

## 1. A bivalent chain costs one component, independently of its length

Use the finite simple dyadic-free physical setting, of order at most the one-defect minimum N, of [linear terminal counting](linear_terminal_unbounded.md#1-statement). Take fixed distinct connected ends and a longest path Q between them. Let k be the price count minus one. Distinguish r chains, each a simple path whose internal sites have degree two and are not the specified ends. Let z bound the number of sites below degree three **outside the open chains**. We can take chains with disjoint interiors and no ends inside other chains. Then
\[
             |E(Q)\setminus\textstyle\bigcup_j E(C_j)|
                               \le C(k+z+r+1).                   \tag{1}
\]
Here C is absolute and the chains may be very long.

Indeed each open chain either lies wholly on Q, with both endpoints there also, or misses Q. The sites of Q outside the open chains lose at most z low sites and two specified ends before the assignment argument of the cited proof. All chord ends cost \(O(k)\). Each remaining counted site has an off-Q neighbor and is assigned to one component. The number of nonfull components is at most \(z+r\) since an open chain missing Q lies in a single component. Different full components used this way have different representative feet and hence number \(O(k)\) by the precise assertion in §1 there. By the tree estimate used in that section the total assigned sites are at most four times the number of components plus \(O(k)\). Every counted edge of Q has both ends outside the open chains. This gives (1).

Here is a useful way to attach the chains. Start with one open physical support with h exterior contacts and all open degrees full after restoring all contact edges. A proper path of length p between two contacts is available. Append two real tails of combined length T from two specified ends to the path, either tail possibly trivial. Require that this is a simple end-to-end path and that the tails miss the open support. Keep the support and all its contacts and incidences, including contacts not on the witness. Keep precisely the tail edges in addition. Thus other contacts may lie on the tails. Use this only in an actual simple dyadic-free union of order at most N. Splitting tails at contacts gives \(r\le h+2\), and \(z\le h+2\). Writing m for the maximum length between the specified ends gives
\[
        p\le m-T\le C'(k+h+1).                                 \tag{2}
\]
In particular, if \(h=o(p)\), \(p\to\infty\), and \(T=O(p)\), the price count is \(\Omega(m)\). Importantly, the two tails were entirely used by **one** witness. No simultaneous visits to arbitrary contact pairs are assumed. The longest path for (1) need not use the two tails entirely.

## 2. Signed rank on a geodesic

Let a rail have logical integer coordinates, increasing by one per logical edge. Choose fixed physical passages for the rail edges of positive integral lengths. Thus in physical coordinates \(\xi\) the distance on any interval is its logical length plus a nonnegative **uplift**. Take one positively integer-weighted tree T, touching the rail just at h distinct contacts, each a pendant leaf. Realize each tree edge on a separate private physical path of its weight. Write \(d(i,j)\) for the tree distance, identifying a contact with its logical coordinate. Assume
\[
                d(i,j)\ge |i-j| \quad\text{for all contacts}.   \tag{3}
\]
In the application even the logical tree distances have this property. The chosen physical rail itself need not be geodesic.

Suppose \(h\to\infty\) and the total uplift within the closed contact hull is \(o(h)\). Translate the set of lengths of actual paths between the two hull ends in the union by subtracting the physical rail length, and call this set A. If \(\max A=O(h)\), then
\[
                           |3(A-A)|=\Omega(h).                  \tag{4}
\]
The implied constant may depend on the upper bound. Zero is in A. The signed set permits three independent differences with repetitions. It is not asserted to be a positive menu.

First suppress contacts badly affected by uplift. Call a contact bad if some interval in this hull having that contact as an end has uplift greater than its positive logical length. Of these witness intervals select disjoint closed ones greedily by decreasing length. Each omitted one meets one selected at least as long, so is contained in its threefold enlargement about the center. Each enlargement contains at most four times its selected length in integer sites. The summed length of the disjoint intervals is at most the total uplift, so only \(o(h)\) contacts are lost. For any remaining pair the physical gap is at most twice the logical gap.


Group consecutive surviving contacts into disjoint triples. In each triple \(a<b<c\) choose one of the two adjacent pairs with **positive** logical gain
\[
                    \ell_{ij}=d(i,j)-(j-i),\qquad i<j.
\]
Such a pair exists: otherwise the route between a and c via b would give \(d(a,c)\le c-a-2\), because b is a leaf with its final edge traversed twice. The physical gain \(g_{ij}=d(i,j)-(\xi(j)-\xi(i))\) from any pair of the retained contacts is in A. In particular \(g_{ij}\le\ell_{ij}\). The chosen pairs have disjoint closed rail ranges.

Greedily take a pair with largest remaining \(\ell\) and discard all other remaining pairs with tree path meeting the winner's tree path. Consider a winner and a pair it discards, ordered on the rail as \(a<b<c<d'\). The two tree paths ab and \(cd'\) meet. Hence their combined length equals the combined length of at least one of the other pairings, \(ac,bd'\) or \(ad',bc\). Indeed in a tree the two crossing pairings of a four-leaf split have the common maximum total, and the third pairing has disjoint paths if its total is less. This follows immediately on suppressing degree-two vertices in the four-leaf subtree. Denote the equal pairing by \(ij,kl\) in increasing order within each pair. Consequently
\[
 \begin{aligned}
     \ell_{ab}+\ell_{cd'}-\ell_{ij}-\ell_{kl}&=2(c-b),\\
     g_{ab}+g_{cd'}-g_{ij}-g_{kl}&=2(\xi(c)-\xi(b)).
 \end{aligned}                                                   \tag{5}
\]
The first identity and (3) give \(c-b\le\ell\) using the winner's gain. On either side the near endpoints of the discarded pairs are distinct. Thus the winner's load r, counting itself and its discarded pairs, is at most \(2\ell+1\). The second identity gives at least \((r-1)/2\) distinct positive elements of \(2(A-A)\) in \([1,4\ell]\), using one side only. Each comparison there uses four actual single substitutions. The equal sum of tree distances does not authorize using both intersecting tree paths at once.

The winners have mutually disjoint tree paths as well as disjoint rail ranges, so all their physical gains can be taken independently. In particular
\[
             \sum_{\rm winners}\ell\le\max A+o(h)=O(h).
\]
Their loads sum to \(\Omega(h)\). Choose a sufficiently small fixed \(\lambda>0\) and keep only winners with \(r\ge\lambda\ell\). These carry \(\Omega(h)\) total load, hence \(\Omega(h)\) total \(\ell\) as well. Let L be the largest remaining \(\ell\). The winner of that size and zero in (5) give a set \(B\subseteq 2(A-A)\cap[0,4L]\) of size \(\Omega(L)\). This also holds when L is bounded.

The positive physical gains of the kept winners sum to \(\Omega(h)\), by the total uplift bound. They are at most L each. Their prefix sums including zero are in A. Greedily keeping sums starting with zero and increasing by more than \(4L\) on each selection gives \(\Omega(h/L)\) sums: gaps between selections are at most \(5L\), and the final unused increment at most \(4L\). Their translates of B are pairwise disjoint in \(3(A-A)\). This proves (4).

No estimates about a growing number of simultaneously used witnesses in (5) are needed. All simultaneous positive choices occur among disjoint winners only.


## Finite controls

The [script](check_geodesic_tree_rank.py) and [receipt](check_geodesic_tree_rank.txt) test the tree identities, load bounds, translations and disjoint choices on 4,000 sampled trees and the fixed-tail inequality \(m-T\ge p\) on 250 small weighted networks. The tree sample gave 24,287 winner-versus-discard comparisons. These checks do not certify the asymptotic estimates or the one-defect comparisons.
