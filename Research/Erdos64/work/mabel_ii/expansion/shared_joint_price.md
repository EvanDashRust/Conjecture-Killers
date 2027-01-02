# Simultaneous cheap access to subpower many prescribed edges

2 January 2027 UTC. A graph-theoretic consequence of small finite distances after deletion. In the price application even choosing a subpower number of specified **real edges on a single high route** cannot certify escape from the low hull. We allow any new order and orientations of the required edges. The proof uses the local jump supply of [the gap collars](radial_gap_collars.md#1-a-finite-statement) and the [four-link switch](shared_anchor_matching.md#4-actual-third-destinations) with bins defined by the required edges themselves.

## 1. Finite theorem

Let G be any finite simple graph. Take distinct terminals s,t and k specified edges which all occur on a single simple s,t path. Put \(b=k+1\). For an integer \(d\ge1\) assume
\[
              |F|\le2b\quad\Longrightarrow\quad
                       \text{every component of }G-F
                             \text{ has diameter at most }d .
\]
Then a simple s,t path through all k edges exists at price
\[
                          \boxed{\quad \le 10^5 b^3 d^3.\quad}    \tag{1}
\]
The incidence choices can be specified even at a common vertex if the original simple path has them. No degree assumption, order comparison or prohibition of specific cycle lengths enters this finite result. It applies to **unit edge counts**, including choosing actual edges inside physical slot expansions.

Choose P shortest among the eligible paths. Cut its ordered vertex list **between** the tips of each of the k required edges to give b disjoint consecutive nonempty bins. They include singletons between consecutive required edges. Every interval internal to a single bin omits all required edges. A jump is a path of length through d between two P sites in different bins, otherwise missing P and using no P edge. We use these rules.

* Any path of length through \(2d\) between sites of one bin, otherwise missing P, pays at least its P displacement. Otherwise substitution shortens P preserving all requirements. In particular two jumps with starts in one bin more than \(2d\) apart have disjoint open parts. An open meeting gives a shorter connection in that bin.
* In two fixed bins the landing tips of two jumps must be in reverse order, allowing equality, whenever their starts are more than \(2d\) apart. Indeed in strict forward order the two jumps and the reversed intervening P portion give one s,t path omitting just the two within-bin gaps. The original starting gap already pays more than the added prices. All required edges survive, including on reversed portions.

## 2. Spaced bands give a matching

In one bin A use centers c in P coordinates at least \(2d\) from its ends and mutually spaced by \(10d\), taking as many as possible. There are at least \(|A|/(10d)-2\) such centers. For each c, more than \(2b\) different destination sites are possible on jumps from \([c-d,c+d]\). Otherwise delete all those sites, which are outside A. The sites c and \(c+2d\) are still connected through A and thus have a path of length through d. Split this path at its P visits. At least one leg pays less than its P displacement. The first such leg starts within d of c. It uses no P edge and must end outside A by §1. This was a jump to a deleted site, impossible.

Thus at each c there are two distinct possible destinations in some one other bin B. Fix such a B for c. For a fixed ordered bin pair A,B, keep the **earlier** of the two B sites and an actual witnessing jump. The resulting jumps have different tips on B in strictly decreasing P order as the centers increase. Indeed both possible targets of any earlier center are at least the larger target of the later center, by §1. All chosen A tips are separated by at least \(8d\), so the surviving jump interiors are mutually disjoint.

## 3. Exits from inside an ordered matching

We claim any such list of jumps between A,B has size
\[
                                 r\le 1000 b d^2 .                \tag{2}
\]
Assume the opposite. Index the rungs by increasing A sites \(a_i\), \(1\le i\le r\), and write \(b_i\) for their B sites. On A define the rank of a site as the number of \(a_i\) through that site. On B use reverse P order, counting the \(b_i\) through that site. Thus each pair of tips has rank i. A path of length through d otherwise off P between sites on these two bins changes rank by at most \(5d\).

Indeed this is clear for a leg staying on one bin by the displacement rule. For a jump between the bins with rank change greater than \(5d\) there is a rung of intermediate index interleaving in the original P order with the jump and with A sites more than \(2d\) apart. Such a rung can be chosen by staying at least two indices from the lower and upper ranks. The order is strict on B as well. This violates the second rule of §1.

Call a site of either bin deep when its rank lies between \(20d\) and \(r-20d\), inclusive. No single P step here can change bins. Consider a third bin C. On each of A and B separately, the deep starting sites of jumps into C either have P-coordinate diameter at most \(20d\) or all such jumps have a **single common landing site**.

To prove this last assertion use one of A,B as source. If two starts farther than \(8d\) apart have different actual landings in C, use two rungs with both source tips strictly before those starts or both strictly after them. In either case take the two extreme rungs on that side, more than \(2d\) away from either start by the depth margin, in either orientation. The four jumps are mutually private off P by §1 and by the original disjointness of the rungs. Choose the side giving four interlaced groups. Explicitly, reading P cyclically with source first, if the opposite bin comes before C take the two earlier rung tips. If C comes first take the later rung tips.

There are now two groups in the source and one in each other bin, two different tips per group. The jumps pair groups one and three and groups two and four, numbering groups in **actual linear P order**. Cyclic shifting by whole groups preserves this pattern. Within the two paired groups the matching is reversed, by §1 or the original matching order. Consequently with the tips numbered 1 through 8 linearly, use the traversal
\[
                       1,6,7,4,5,2,3,8 .
\]
It uses the four jumps and the intact P intervals between 2 and 3, 4 and 5, and 6 and 7. The two outer P tails are restored. It loses only the gaps **inside** the four groups, each wholly inside a bin. One gap already costs more than \(8d\) against four jumps of total cost through \(4d\). This gives one strictly shorter s,t path still carrying every specified edge. The two far-apart starts must therefore have the same landing. When the whole source diameter exceeds \(20d\), each remaining start is farther than \(8d\) from at least one extreme, proving the common-landing assertion.

## 4. A long interval of ranks in a single deletion

For each of the two source bins and each third destination bin delete the one common landing if in that case. This removes at most \(2(b-2)\) sites, none in A or B. In the other case mark the closed integer range of starting ranks as exceptional, of at most \(20d+1\) ranks per list. Mark also the ranks outside the deep range. Thus the unmarked ranks are a union of at most \(2b+1\) consecutive ranges and the number of marked ranks is at most \(100bd\). If (2) fails, one range has more than \(30d^2\) consecutive ranks.

Choose two A tips in this range with ranks \(i,j=i+6d^2\), both at least \(6d^2\) from its ends. Their P connection in A survives. In the deletion take a path of length through d between them. Split at all P visits. As long as the rank is unmarked, no P step can leave the two bins and no jump to another bin is possible by the deleted-site and exceptional-rank choice. Every intervening leg therefore changes rank by at most \(5d\). There are at most d legs. None can leave the indicated range and the total rank change cannot reach \(6d^2\), a contradiction. This proves (2). The original rungs used for excluding other jumps are **comparison witnesses** on the original P. They were not required to give any route in the new deletion.

Summing over at most \(b-1\) choices for B in §2 gives
\[
                   |A|\le 10d(2+1000 b(b-1)d^2).
\]
For \(b=1\) the shortest path already has length at most d. Summing over A proves (1).

## 5. Uniform physical consequences

In a 2-connected dyadic-free X of order \(n\le2N\) and \(n^{o(1)}\) low sites, use all inputs of [the damaged diameter result](shared_damaged_diameter.md#1-statement-and-inputs). A feasible demand of **any subpower number** of edges on one path with prescribed terminals is attainable at subpower price by (1). The conclusion survives subpower vertex and edge losses whenever the simultaneous demand is still feasible. For an unordered set of prescribed sites on a path simply specify one edge there per requested site from one witness. For a cycle through a nonempty specified edge set, open at one of those edges and delete that edge from the graph for (1). The resulting path plus the restored edge is simple. The assertion gives no prescribed order, no pricing of two disjoint prescribed pairs and no simultaneous use of two different orderings.

The same comparison works on a true two-contact opening **with no restriction on its order ratio**, when the open set retains all X stars, using just its edges incident to that set. To check diameter in that graph after subpower deletions take any surviving path. Split at visits to its two poles and remove the incident first and last steps in each part when necessary. The remaining sites of that part connect in X after deleting both poles as well as the earlier losses. The subpower shortest connection in this deletion stays inside the open set. Restoring the trimmed edges and simplifying gives the required metric bound. In the absence of a direct pole edge the new passage between the poles is automatically proper. For an opening with subpower many exterior labels, use the analogous deletion of **all** contacts in X and retain just the specified two for the test. This works separately at each admissible pair and only on demands feasible through the open set.

In particular take the actual refreshed bank of [Vivian 991 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/890005e2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-991.md) with genuine receiving opening at x,y. Let a be the low ceiling and j the first attainable high price, with no permitted terminal price strictly between. If \(j\ge n^\epsilon\) for fixed \(\epsilon>0\), every subpower list of edges from any single high x,y passage can occur together on at least one **low** passage. The whole site and edge hull is therefore already full in that opening. More quantitatively there exists \(\delta(\epsilon)>0\) such that the same assertion holds for up to \(n^\delta\) specified edges at all sufficiently large n, by a contrary sequence with vanishing exponents and (1). A proper outside owner at this gap is impossible. Thus the fact that a bank reopens a price window does not by itself supply another private receiver. This observation does not prevent a missing interval among the actual prices of the full low hull.

[Checks](shared_joint_price_check.py) and [receipt](shared_joint_price_check.txt) test the simultaneous length bound ingredients, reversed marked edges and the landing-order reversal. No external estimate on the ratio of a fixed price scale to an unknown first witness order is used.
