# Long self-returns are sparse when the packing rewards splitting

Fix an integer L≥1. In a finite simple graph choose vertex-disjoint cycles of lengths at least L maximizing the sum of

    f(x) = x + L^(1/4) x^(3/4).

Their total physical order is m. Consider any mutually private family of actual simple returns to this packing: all tips distinct and all interiors disjoint from one another and from every perimeter. A self-return has both tips on one rim; its span is their shorter circular distance, in edges. There are absolute A_0,C such that for every A≥A_0,

    # self-returns of span at least A L ≤ C m (A^(-1/2) + A^(-5/16)/L).       (1)

There is **no assumption on return lengths**, maximum degree, dyadic exclusion, orientation of the sockets or the number of other rims. The result uses a four-return exchange after an initial two-return exchange. The opposite-sign [scale-dispersion optimizer](perimeter_scale_dispersion.md) controls inter-rim links; the two conclusions apply to different choices of packing.

## Splitting one rim by two or four physical returns

Write alpha=3/4 and let x be a rim's length. If a replacement splits it into two disjoint simple cycles of lengths u,v≥L, of total Q≥x−a, then optimality gives

    2a ≥ (1−alpha)L^(1−alpha) min(u,v)^alpha.                     (2)

Indeed f(Q)≥f(x)−2a, since f'≤2 on lengths at least L and Q≥2L. By concavity of the power function, (u+v)^alpha−max(u,v)^alpha≤alpha min(u,v)^alpha. Thus f(u)+f(v)−f(Q) is at least the right hand side. All untouched rims remain available.

On this rim consider returns of span in [D,2D), D≥A_0 L. Partition the rim in cyclic order into bins of k to 2k consecutive sites, where k=floor(L^(1/4)D^(3/4)/1024); for large absolute A_0 we have k≥2 and 4k<D/4. Such a partition follows by using floor(x/k) pieces and distributing the remainder. Only rims of length x≥2D contribute. The number of ordered pairs of bins that can receive such a return is O(xD/k²). In fact there are O(x/k) bins and a tip within circular distance 2D of a given bin lies in O(1+D/k) others.

Fix a pair of occupied bins I,J, and call their two exteriors the rim arcs between the bins. Their lengths are both at least D−4k≥D/2, by measuring both ways from any two tips of a return of span at least D. Use forward rim order within both bins. If two connections reverse order between I and J, remove the short arc between their tips in each bin and use both returns. This makes **two** cycles, each with one return and one complementary arc between its own tips. Their lengths are at least D/2. The total lost length a is at most 4k. This violates (2) with our constant. Thus *all* the connections of this family between these two bins are in the same forward order at both ends. This order is forced despite completely arbitrary matching in the input.

Write the tips in this order as x_i,y_i and let s_i be the sum of their unit coordinates in the two bins, with either starting coordinate zero. The s_i strictly increase by at least two and have total range at most 4k. For any i<j<h<l remove just the short arcs from i to j and from h to l on both bins, and use the four returns at the chosen indices. The two cycles now are:

* an inner cycle on returns j,h and the two forward rail intervals between their tips;
* an outer cycle on returns i,l and the two arcs going from the last chosen tip of one bin to the first chosen tip of the other in cyclic order.

These cycles are simple and vertex-disjoint; all arcs listed occupy pairwise disjoint closed intervals except for their specified attachments to the returns. Their combined length is x−a plus the sum of the four actual prices, where a=(s_j−s_i)+(s_l−s_h). The inner length is at least g=s_h−s_j, while the outer length is at least x−4k≥g. If g≥L both qualify. Therefore

    2[(s_j−s_i)+(s_l−s_h)] ≥ (L^(1/4)/4) g^(3/4),  whenever g≥L.  (3)

No assumption about the interchangeability of interior paths was needed.

## Counting all ordered connections within the two bins

First take all consecutive s-gaps of size ≤L. Their union has hull length O(L), or is empty. To see this take the first and last such gaps. If they have a common end or coincide the bound is immediate. Otherwise their intervening distance is less than L or is O(L) by (3). This bounds the number of those gaps by O(L).

Next consider size in [G,2G) for dyadic scales above L (one may start at L then double). The same two-extreme-gap argument puts them all in an interval of length O(L(G/L)^(4/3)), since G≥L. Their intervals have disjoint interiors and lie also in a total range of at most 4k. Their number is therefore

    O(min(k/G,(G/L)^(1/3))).

If k>L, sum the geometric estimates on either side of G=L^(1/4)k^(3/4), obtaining O((k/L)^(1/4)) gaps of size greater than L. If k≤L the total number is already O(L). Including the first rung, this gives O(L+(k/L)^(1/4)) returns per bin pair. The +1 is harmless. The crucial feature is the use of *two separated pairs* of nearby rungs, even when neither of the pairs alone would split the rim.

Multiply by the bin-pair count. The shell [D,2D) on this rim contributes at most

    C x [(D/L)^(-1/2) + (D/L)^(-5/16)/L].

Indeed k is comparable to L(D/L)^(3/4). Sum over all rims, then over D=AL,2AL,4AL,... . Both geometric series converge, proving (1).

## What localizes and what still needs routing

Use the [access theorem](maximal_perimeter_switches.md) in a large graph attaining the one-defect minimum of maximum degree at most fixed Δ. For fixed step count t and sufficiently large L, a nonempty f-optimal packing has cm disjoint adjustable returns, c=c(Δ,t)>0 independent of L. The largest prices in the menus exceed L for at most O(m/L) returns. Indeed f(x)/x is between 1 and 2 on eligible lengths; take the physical even-subfamily exchange retaining at least half the touched perimeter order. New physical order is at most twice the old touched order by optimality. Thus k long returns lose at most the number of rims to the parity forest, and their retained prices sum to at most 3m/2.

Choose A fixed sufficiently large for (1). A positive fraction of m returns now either connect different rims with total price ≤L or are self-returns of span ≤AL and total price ≤L. If a positive fraction are of this second type, a subfamily of order Omega(m/(AL+1)) has pairwise vertex-disjoint short rim arcs, by greedy thinning on the distinct tips (each conflict has a tip within distance 2AL of a chosen tip). Substituting the returns for these arcs gives **simultaneous independent physical changes** on the original rims. Each selected switch has t+1 options of step two. For fixed L the price and the span are bounded independently of the circumference. On one rim with h disjoint switches select every switch; each passage substitutes for a disjoint interval and all the resulting lengths form a step-two run of width 2th. They can have odd baseline. A single switch whose short arc is the complement of all other sites is impossible, and with a single switch the remaining complementary arc still joins its tips. When the switch family nearly covers the perimeter, the intervening rim edges still concatenate the disjoint substitutions to one simple cycle.

Thus in the self-return case this objective rules out a dense family consisting entirely of far nested or permuted tips. It does not by itself force an even run containing the correct absolute length. In the inter-rim case the comparator used here does not give the different-scale conclusion of the other optimizer. All statements are written proofs. The independent physical routing replay `python split_rim_replay.py` checks the two switch orders and the four-return exchange and counts actual edges in the new components.

