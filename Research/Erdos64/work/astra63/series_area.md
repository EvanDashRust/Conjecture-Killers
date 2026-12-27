# A uniform bound for arbitrary series and parallel assemblies

Use exactly the [finite expressions](series_density.md#finite-expressions) with fixed primitive bound B. Series may contain arbitrarily many descendants of arbitrarily different orders and include joins of cost zero. Count repeated occurrences separately.

**Theorem.** There is a computable \(T(B)\) bounding the weight of **every fork** satisfying the rules, with all descendants counted. Assign weight one to each primitive and each fork, zero to the joins and unit options. Thus a physical expansion with primitive order at most B has order at most \(BT(B)\). A single top series may still be arbitrarily long. In a large such series the prices contain a whole interval reaching more than twice its lower endpoint.

The proof uses the [surplus theorem](series_density.md) and elementary two-rail arguments. All choices are made within the expression. When applied to graph pieces the interpretation is always by physical simple paths and cycles.

## Surplus pays for the entire tree

Recall \(m=\max X,\ f=|X|-1,\ s=2f-m\) for a charged price set X. Write s of a piece for s of its charged set. A bound on m gives a bound on weight w. On a series with k terms \(m=\sum m_i-z\ge\sum(m_i-1)+1\), where \(0\le z\le k-1\). At a fork the maximum increases by at least two over each child. Thus both the depth and arity are bounded. Also \(m\le Bw\) by summing upper costs, with each fork adding just two.

For a fork let S be the series in its larger-maximum branch. If the opposite branch is nonunit write \(A=1+Y\) for its prices. Then
\[
                    s(P)\ge s(S)+2\max(0,s(Y)).                    \tag{1}
\]
For a unit take just \(s(P)\ge s(S)\). On \([1,\max A]\) pair each integer with a possibly identical integer so the sum is a power of two. For upper end r reflect \([D-r,r]\) about \(D/2\), where D is the least power **strictly greater** than r. Recurse on the remaining initial segment. This is a bijective involution. At least \(2|A|-\max A=s(Y)+1\) members of A have their partner in A. None of these members can belong to the first branch since the two alternatives would close a dyadic. The prices from A are at least three. In all cases the opposite power adds at least one new price as in (4) of the surplus proof. Since \(m(P)=m(S)+2\), this proves (1).

### Where a step can have zero gain

Choose U so that \(s(X)\ge1\) for all pieces and nonempty series with \(m(X)\ge U\). Choose \(V>U+B+4\) sufficiently large that adding any piece with maximum below U to a sum of maximum at least V gives [the full diameter increment](series_density.md#series-addition). This is uniform by \(f\ge m/B\). Call a child large if \(m\ge V\).

For a series containing a large child start with that child. Add the terms below U first, gaining at least one in s for each by \(2d(X)-m(X)\ge1\) and the full diameter increment. Add the remaining terms by superadditivity of s. Here the order is used only to compute the sum of price sets, and all identifications can be applied last since they increase s. The intermediate sum with ordinary joins is an allowed series. Thus
\[
        s(\text{series})\ge\sum_{\text{large children}}s_i
                                      +\#\text{other children}.    \tag{2}
\]
If there is no large child, for all sufficiently large numbers k of terms we have \(s(\text{series})\ge k/2\). Indeed by [the integer sum argument](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) all prices between the sum of minima and the sum of maxima, with z subtracted, occur apart from a possible \(V(V+1)\) loss at each end. Each set has a difference of one or two, both parities and maximum below V. Before these losses \(2\sum d_i-\sum m_i\ge k\). The cases with no large child and k below this fixed threshold have bounded maximum and weight. Call these last series and the unit options light.

Take the tree of large pieces, starting at a large fork. Join it directly to its large children in either branch, skipping the series notation. It is ancestor closed. For each vertex v of this tree put
\[
                   g_v=s(v)-\sum_{\text{large children}}s_i .
\]
Then \(g_v\ge0\), and the number of small children outside the tree at v is \(O_B(1+g_v)\). Apply (2) to either series containing a large child. Otherwise its number of terms is bounded or at most twice its surplus. If the chosen S contains no large child then \(m(S)=m(v)-2\ge U\), so \(s(S)\ge1\) even in the light case. For the opposite branch (1) costs nothing if it is light and has nonpositive surplus. For all other nonunit cases it pays at least the large-child sum there, with an additional unit if that sum is positive. This proves the claims.

A leaf has \(g_v\ge1\). At a vertex with just one large child and \(g_v=0\), S must consist of **just that one child**, and the other branch is light. Thus any consecutive run of these vertices has unit rails and uniformly bounded rung prices. Each step uses exactly two edges to the next fork and the other branch is a unit or supplies a bounded power. Any two of these prices close along the rails by the fork rule. The [aligned bound](mixed_aligned.md#counting-lemma) gives a uniform length bound on a run.

The sum of the gains is the root surplus. There are at most that many leaves and hence at most that many branching vertices. The vertices with positive gain and those branching leave only \(O(s(\mathrm{root}))\) maximal zero-gain unary runs, by suppressing the runs and counting the resulting edges, including a possible top run. Summing their lengths and the small-child estimates, using bounded weight for a small child, gives
\[
                      w\le C_B(1+\max(0,s))                     \tag{3}
\]
at every piece. The same holds at any nonempty series by (2) and the no-large case.

Two consequences will be used. First \(w=O_B(m)\) since \(s\le m\) and \(m\ge2\). Second, uniformly on all pieces and nonempty series,
\[
                     m(X)-2\min X\ \ge\ c_B m(X)                \tag{4}
\]
for some \(0<c_B\le1\). Indeed \(s\le2d-m=m-2\min X\), and \(m\le Bw\) with (3) gives the positive fraction for large m. At bounded m use the one-unit margin in the hypotheses.

## Long chains with bounded mean weight

Take a descending chain of h forks. At each fork i follow one nonunit branch and one child in it toward the next fork. For a last step one may stop at any child. Keep the opposite branch as a rung with a chosen physical price \(p_i\), a unit or a power as allowed in the rules. On the continuing branch keep the other children in the series as side terms. Let \(z_i\) count all identifications on the continuing branch, so it is at most the number of side terms. The possible advances are
\[
                        2-z_i+\sum_{\rm side} X .
\]
They are at least two. If there is a side term we call the index active. Two advances differ by one or two at an active index. Use the smaller of those two advances as reference \(g_i\), fixing both options. Otherwise \(g_i=2\). Put \(F_1=0,\ F_{i+1}=F_i+g_i\). By the fork rule the following price and all its independent variations at intermediate active indices are forbidden to be dyadic, for every \(i<j\):
\[
                         p_i+p_j+F_j-F_i .                       \tag{5}
\]
The branch at i goes all the way to the opposite rung at j. This uses one reference at i as well. Index j contributes only its rung. The displayed sums use one simple passage in each intervening piece, even with identifications.

The weight of a step is one for its fork plus all weights in its opposite branch and all its side terms. These weights are disjoint over the chain. Both \(g_i\) and \(p_i\) are at most \(B+2\) times the step weight. We show that at bounded mean step weight h is bounded.

Otherwise take \(h\to\infty\) with mean at most C. In runs of inactive indices the rails have unit steps. For a fixed large T discard the steps of weight above T, at most \(Ch/T\) in total. The [aligned estimate](mixed_aligned.md#counting-lemma), using a power S greater than \(2(B+2)T+8\), gives
\[
             h-a\le14Ch/T+(8S+6)(a+1)
\]
where a counts all active indices. Take \(T>56C\). Thus a positive fraction are active and then a positive fraction are active with step weight below a second fixed bound. Thin to a common \(p_i=p\) and common parity of \(F_i\) on a positive fraction. Their clock positions have positive density in a power-of-two interval \([0,P)\) of order \(O_{B,C}(h)\) since the total of advances is at most \((B+2)Ch\).

Use the [dyadic subdivision argument](mean_connected_layers.md#many-active-layers-at-bounded-cost) in the following form. Let \(\alpha>0\) be a lower bound for that density. Take a fixed power R greater than \(2048/\alpha\). Divide the interval into R equal children. If any has density below \(\alpha/2\), another has density at least the current density plus \(\alpha/(2R)\). Descend to it and repeat. This happens only boundedly many times. Thus for growing h a parent of length \(Ru\) with \(u\to\infty\) has all R children of density at least \(\alpha/2\). Set \(D=Ru/4\) and take selected positions in children numbered 0 and \(R/4-4\) from zero. Their difference lies between \(D-5u\) and \(D-3u\). For large u the price (5) is even, below D, and short of D by at most \(5u\). The intervening whole children carry more than \(6u\) selected indices. Their independent steps one or two give every even increase up to at least their number minus one, pairing any unit steps. Thus D occurs, a contradiction. This version needs no classification of connected cubic layers or assumption of a cubic host.

## Many primitive choices on one maximizing route

Consider a series S with physical branch \(1+S\) of large maximum M. Its weight is \(O_B(M)\) by (3). At each fork pick a branch attaining the maximum and retain all its children. Start at every piece of S. This gives the forest of one actual maximum route, with primitive leaves. Choices in its retained children are independent in the original passage. In this forest a fork v with k retained children has
\[
                   m(v)=2-z_v+\sum_{i=1}^k m_i,\quad
                                      0\le z_v\le k-1.            \tag{6}
\]
At the initial series the corresponding external constant is \(1-z_0\). Every chosen branch is nonunit.

There are at least \(c M\) primitive leaves here for some fixed \(c>0\) and all sufficiently large M. Otherwise take a sequence with \(o(M)\) such leaves. There are \(o(M)\) roots, branching vertices and maximal unary runs. Along each unary run we have two unit rails. The total weight of the corresponding steps over all runs is \(O_B(M)\). Discard those above a large fixed T and use the aligned bound on each run as above. This bounds the total number of unary steps by \(O_B(M/T)+o_T(M)\), with coefficient of the first term independent of T. Take the limit before increasing T. Hence there are \(o(M)\) forks in the forest, impossible by (6) and the upper bound B per primitive.

## Pruning at a fixed fraction of the price

Fix small \(\epsilon>0\) and keep just the vertices with \(m>\epsilon M\) in this maximizing forest. The quantity \(m-1\) is superadditive over the chosen descendants by (6), including the analogous estimate with \(M-1\) at the top series. Thus the kept forest has at most \(2/\epsilon\) leaves for all large M and boundedly many branching vertices and unary runs. At large M no kept vertex is primitive.

Any unary run **after pruning** has length \(o(M)\). A linear length would give bounded mean step weight by the total weight bound, contradicting the preceding chain result. Here we need that result because there may be unkept side terms on the continuing branch. It follows that there are \(o(M)\) kept forks in total.

Let the fringe consist of the first unkept pieces, including any unkept roots. They partition the selected primitive leaves among their own maximizing subtrees. If their charges are \(m_i\), repeated substitution gives
\[
             M=q+\sum_{\rm fringe}m_i,\qquad
             q=1+2\,\#\text{kept forks}-z_0-\sum_{\rm kept}z_v
                         \le o(M).
\]
This last inequality is one-sided. Many identifications can make q negative, which helps below. Moreover
\[
             M-o(M)\le\sum_{\rm fringe}m_i\le 2M,\qquad
                               m_i\le\epsilon M,                  \tag{7}
\]
since \(\sum(m_i-1)\le M-1\) and \(m_i\ge2\). Every price \(q+\sum x_i\), choosing \(x_i\in X_i\) independently on the fringe, is an actual branch price.

### A whole interval inside the branch

Choose \(0<\delta<c_B/10\), then \(0<\epsilon<\min(\delta,c\delta/8)\). Order the fringe by decreasing ratio of selected primitive count to \(m_i\). Reserve the shortest prefix of weight \(\sum m_i\ge\delta M\). Its total is at most \((\delta+\epsilon)M\). By the average ratio and (7) these pieces contain at least \(c\delta M/2\) selected primitives. Keep their maximizing routes fixed apart from the choices at those primitives. The integer sum argument, now at bound B, supplies an entire interval of width at least
\[
                          c\delta M/2-2B(B+1)>\epsilon M
\]
for all large M. For the sum of these reserved charged sets the upper endpoint minus twice the lower is at least \(-(\delta+\epsilon)M\), since even the largest attainable price there is at most that total.

Each remaining fringe piece has spread at most \(\epsilon M\). Append just its two extremes to the interval, giving another whole interval by overlap. This gains at least \(c_B m_i\) in upper minus twice lower by (4). Finally translate by q, losing q. Therefore the actual branch prices contain all integers of some \([u,v]\) with
\[
              v-2u\ \ge\
              [c_B(1-\delta-\epsilon)-(\delta+\epsilon)]M-o(M).
\]
The coefficient is positive. This proves the interval assertion using mutually compatible physical choices on a fixed upper route. No union of alternatives at a fork was treated as an independent sum.

## Closing and making the bound effective

If forks of unbounded maximum existed, at one such fork along each example take the larger-maximum branch. Its interval has diverging excess as just proved. If the other branch is bounded along a subsequence use any one of its prices. Otherwise take its own interval on a subsequence of diverging maxima. The resulting sum interval has upper endpoint at least twice its lower endpoint and thus includes a power. The lower endpoint is at least four since at most one unit is present. This contradicts the fork rule. Maximum and hence weight are bounded.

Here is a terminating search without extracting numerical rates from the limit arguments. Use all primitive sets permitted by [the rules](series_density.md#finite-expressions). For successive positive heights enumerate all allowable forks with that exact height, counting a primitive at height zero. At a new height with all smaller heights enumerated, take an integer \(J\ge B\) bounding all their charged maxima.

There is a computable bound on the number k of terms in either series at the new fork. For \(k\ge J+1\) the integer sum rule gives a physical interval with excess at least \(k-1-3J(J+1)\), using the one-unit margin of the terms, the external charge one and any helpful identifications. In particular at \(k\ge L=6J(J+1)+6\) this is at least \(k/2\). Two such long series are impossible across a fork. Its other option has some price at most \(1+LJ\), including the unit case. So \(k\le 2(1+LJ)\) suffices throughout. Enumerate using this finite length cap and test the actual set rules. Stop at the first empty height. A higher admissible tree would contain a fork of that height. The proved bound ensures termination. One plus the largest fork weight found, or one if there is no fork, suffices for \(T(B)\).

This is a written termination argument. No computation to the returned bound has been performed.

The [small controls](check_series_area.py) test the additive inequalities, both interface charges, dyadic pairing, the one-new-price recurrence, the two reflected cuts and the seed plus extreme-price extension. See the [receipt](check_series_area.txt). These checks enumerate integer sets and small recurrences. They impose only the hypotheses of the individual arithmetic steps and make no assertion that the sets are realized by full poles. Use Python 3.10 or later with assertions enabled.
