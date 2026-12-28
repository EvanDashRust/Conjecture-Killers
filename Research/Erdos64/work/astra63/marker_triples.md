# Omission of a real slot during a three-port change at the marker

Use the hypotheses of [cut compensation](cut_compensation.md), in particular the **least-order** weak singleton failure with no terminal hit. Fix a nonbare g at u,v away from s,t. We keep its complete physical omission in every witness. The original bivalent q is adjacent to s,t in H. Write x,y for the two physical neighbors of s in B.

## The replacement test

Delete the open interior of g, and delete s,q from H, leaving the graph Z with contacts x,y,t. The old connection at these three sites was a tree with prices
\[
                         d_{xy}=2,\qquad d_{xt}=d_{yt}=3.
\]
The contacts are distinct. They can include an anchor of g. Replace this tree by any simple dyadic-free graph K meeting Z at these three sites only. Treat each as a vertex of K with at least one incidence in K, require all fresh sites full, and require no duplicate edge with Z. Require fewer than \(m+1\) fresh sites where m is the open order of g. The comparison has order \(n-m-1+|K-\{x,y,t\}|<n\), with at most u,v low, both of degree at least two.

For each pair i,j of contacts consider **all** simple K-price choices h from i to j, allowing the third contact internally. Suppose that zero and all increments \(h-d_{ij}\) belong to \([d_-,d_+]\), where
\[
              d_+-d_-\le w,\qquad c+2d_--d_+\ge-5
\]
for the interval \([a,2a+c]\) on g with \(w=a+c\). Then there is an i,j pair, a price \(h\ne d_{ij}\) and an actual Z passage of price \(D-h\). Its passage does not use an intermediate contact of its K realization. Restoring the old tree gives an H cycle avoiding g of price \(D-h+d_{ij}\).

Indeed if the comparison has no dyadic the smaller block chain at u,v supplies raw interval excess three. Any simple u,v path uses at most one contiguous K portion, since two separated portions would use four distinct contacts. A portion comprising two successive K paths through a third contact is already a single K path. Endpoints in the contact set cause no exception. Restoring the old tree affects exactly this portion, when present, and introduces only fresh internal sites s,q. Use the common interval calculation with \(C=[a-d_-,2a+c-d_+]\). This gives a physical dyadic in H, impossible. A forced dyadic in the comparison must cross the boundary and has just one K portion by the same contact count. This proves the claim.

## Three specific consequences

The following alternatives all avoid g, with a separate witness permitted for each test. An s-cycle refers to a cycle of B through s, possibly also through t.

1. **A prescribed side.** Keep the old tree and add qx. The prices at xy,xt,yt are \(\{2,3\},\{2,3\},\{3,4\}\). Thus either there is an s-cycle \(D-1\), an s,t path \(D-1\) starting sx, or an s,t path \(D-3\) starting sy. Interchanging x,y yields the reflected requirement too. Equivalently there is a \(D-1\) path from q to x in \(H-g\), through either neighbor of q.
2. **A different offset.** Use a fresh triangle with one lead from each corner, one each to x,y,t. All prices are three and four. Thus either B has an s-cycle of length \(D-1\) or \(D-2\), or a terminal path of length \(D-3\).
3. **A high supporting neighbor.** Suppose y remains full in Z. Join x and t by a direct edge when they are nonadjacent, omitting y from the replacement since it needs no incidence. Then B has a terminal path of length D beginning sx, avoiding g. If adjacent take the two-edge path, already prohibited by no hit. For nonadjacent x,t with no common neighbor in Z one can instead identify x,t whenever u,v remain distinct and unused by the merger. The incident stars of x,t in Z then each have degree at least two, so the merger is full. This gives a \(D+1\) terminal path beginning sx and avoiding g. Indeed the old charge was three, so the single changed increment is minus three, and the calculation applies for \(c\ge1,\ w\ge5\). In the merger argument a u,v passage that does not switch sides is unchanged, and a switching passage expands to the old three-edge path. A common neighbor in Z instead gives a three-edge terminal path through sx, using the convention \(2+1\) for this case.

In items 1 and 2 the order expenditure is at most three fresh vertices, and the increments are contained in \([-1,2]\). For the direct edge in item 3 the only new increment is minus two. These tests apply as stated to any of the original direct edges at the marker, even when that edge is a first lead of an entirely different slot.

An immediate use is that in the absence of any s-cycle avoiding g of either of the two near prices in item 2, one gets a genuine \(D-3\) path avoiding g, along with the \(D-1,D\) paths from the two single-marker comparisons. Item 1 shows that if only one first edge is used by all these \(D-1\) paths and no s-cycle \(D-1\) avoids g, the \(D-3\) path can start with that **same edge**. Neither conclusion prescribes a common exponent.
