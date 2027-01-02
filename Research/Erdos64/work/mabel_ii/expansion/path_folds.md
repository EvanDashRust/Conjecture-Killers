# From one outside vertex to a set of actual labels by splitting only failed blocks

2 January 2027 UTC. A transfer for the opposing lower bound. It applies in particular to a family of components left by a genuine vertex cut. A high-degree cut vertex may be seen many times within one component and in many different components. It is counted just once. Interior stars on damaged subgraphs are paid for separately. We can afford a logarithmic factor for each of two indices. Both logarithms involve the ratio of **total order to the number of exterior sites**.

## 1. Transfer statement

Take q disjoint simple connected through networks \(F_i\), each the union of paths between two specified distinct terminals. Write
\[
 b=\sum b_i,\qquad h=\sum h_i,
\]
where the respective maximum and minimum true terminal prices are \(b_i,b_i-h_i\). There is a common exterior set Y of r actual vertices, disjoint from every network. At all but k internal bivalents in total, supply a private connected part meeting the networks only at this base and having one or more incidences to Y. Keep true edges to Y but no edges inside Y. Off Y the parts are pairwise disjoint, with full stars away from their own bases. The union of these data has order v and is simple, dyadic-free, of order **strictly below N**. When \(r=0\) count every internal bivalent in k.

An individual fold identifies all used labels in Y to one x, retaining all incidences and testing for duplicate edges and dyadic cycles. A passing fold is simple and dyadic-free. On passing, each supplied part is a genuine arm from its base to x. We require the following local input with constants \(C\ge1,\ A\ge1\). It must apply on passing folds of through pieces with some or all of the original private parts, counted at their own bases. For any such piece with maximum \(b'\), spread \(h'\), and \(k'\) internal bivalents without an arm, suppose
\[
                              b'\le C(A+h'+k').                  \tag{1}
\]
We allow no parts at all by the [bare inequality](../../astra63/folded_spread.md#3-a-free-split-and-its-leads) upon increasing C. The empty fold does not add a vertex. A nonempty fold never increases the order of its actual support including the labels.

Put \(\Phi(v,r)=r(1+\log_2(v/r))^2\) for \(r>0\), and zero otherwise. Then
\[
                \boxed{\quad b\le C'\{h+k+A(q+\Phi(v,r))\}.
                                                               \quad} \tag{2}
\]
Here \(C'=O(C)\) with an absolute multiplier. The same proof permits initial networks sharing only consecutive end joints on disjoint chains, with **no decoration of those joints** and the count k, b, h made on the individual networks. The total q is still the number of input networks.

Three uses of (1) are as follows.

* Direct external edges at every supplied site cost \(A=1\). More generally for a common upper bound A on every true price from any supplied base to a first label inside its private part, use [narrow decorations](../../astra63/narrow_decorations.md#1-the-statement), with C absolute and A allowed to vary. This also allows the internal circumference version there with \(A=G\log(2G)\), if the cycles of each part avoiding its base and Y have length below \(G\ge2\).
* For a **fixed** cap J allow any mixture of supplied parts with the preceding base price bound J and those offering an interval of signed excess at least \(E_J\) to one actual name, avoiding Y internally. Use [the mixed result](path_hybrid.md) with \(A=1,\ C=C_J\). The first-label prices survive a passing fold, and every folded base-to-x passage ends by some first visit to Y.
* With just the large signed excess requirement use [the absolute threshold](path_spread.md#5-a-second-proof-with-an-absolute-excess-threshold-and-no-upper-bound-on-h), \(A=1\). There is no restriction relating the spread to that threshold. For the separate regime of large excess compared with spread see [the linear count](path_colors.md).

In every case the other dependencies of the applicable single-vertex theorem are retained.

## 2. What a failure costs

At each test below, restore just the specified parts at unmarked **internal** bivalents of the piece. A duplicate in the fold gives a physical path of length two joining two different actual labels. A dyadic in the fold has to visit x, and opens to a path of that length between different actual labels. Equal labels would give a true forbidden dyadic in the original host. Its internal sites are in the tested piece and its own private parts. The path may use **both poles** of the tested piece, or have both label contacts inside the same private part.

For disjoint pieces, the openings are disjoint off Y. At a fixed power P their projection to Y has no parallel pair, since two would give a cycle of length \(2P\). A simple dyadic circuit of the projection lifts by its private paths to one actual dyadic. As \(r<N\), the projection is 2-degenerate, so there are at most \(2r\) such openings. For a list with only consecutive end joints shared, split it into two alternating lists along each chain and use \(4r\) instead. This permits charging a test visiting a shared terminal only once within a list. We will not project the collection of all ancestor tests at once.

## 3. Selection and loss of stars

Use the block chains, including bridges. Work separately at each initial chain and thereafter at each chain produced by a choice in a block. Start with the given exceptions as marks. At every split carry surviving marks and mark all newly exposed internal sites. Thus every unmarked internal bivalent is original and supplied. No external terminal of an ancestor can become an internal site of a descendant. At a block or chain test restore just the parts at its unmarked internal bivalents. On a union of consecutive blocks the internal joints are now eligible, with exactly the marks already present. A bridge on its own always passes.

At each nonbridge block U, use its two chain ends as poles. Write \(b_U,h_U,k_U\) for its maximum, spread and number of internal marks. Use the following rules.

1. If its fold passes, leave the block unsplit in its chain.
2. If it fails and \(b_U\le2h_U\), stop at it and put its selected path length against \(2h_U\).
3. If it fails and \(b_U>2h_U\), split. Use the [jointly longest rail construction](../../astra63/rail_spread.md#induction-on-order). Both rails have an interior since the minimum is strictly greater than \(b_U/2\) and \(b_U\ge2\). Keep one of the two sides with equal probability, using that side's entire chain. The split is proper even with many alternatives at the poles.

The two through sides V,W have maxima equal to the corresponding two rail lengths. With \(T=2b_U-b_V-b_W\), their spreads sum to at most \(2h_U-T\), and their internal mark counts sum to at most \(k_U+6T\) by the [rung charge](../../astra63/rail_spread.md#counting-contacts-without-an-order-assumption). These bounds apply even if the only **tested** failure uses both poles. The expected sum of \(12h'+k'\) on the next side is at most \(12h_U+k_U\). On splitting a chain into blocks, spread is additive and any mark at an intermediate joint can be set aside once. It is not copied into incident blocks. Consequently
\[
 \mathbf E\!\left[\sum_{\text{unsplit blocks and stops}}(12h_U+k_U)
               +\#\{\text{marked intermediate joints set aside}\}\right]
                                      \le12h+k.                 \tag{3}
\]
All newly exposed sites in a side are internal to that side. A joint which will be used internally in a final group below is covered by (3). The forest is finite by strict order decrease in each split.

## 4. The price and depth costs

Before sampling expose the tree of both possible choices at every split, with fixed tie rules. Use depth i for a block reached after i side choices. At fixed depth all possible nonbridge blocks have disjoint **open** interiors excluding the two poles. This holds for sibling blocks in a chain and for opposite sides of a split. The next depth's open interiors are contained in those at the previous depth. Include the private parts off Y of the restored bases. These are disjoint as well. A failure path can still meet the two omitted poles, but every nonbridge block has at least one open site to pay for these two. Therefore the sum of the powers P of one chosen failure per possible splitting block at depth i is at most \(4v\). Indeed a path of length P has \(P-1\) open vertices off Y, of which at most two are these poles. A particular depth i block is reached with probability \(2^{-i}\).

In any one realization substitute the indicated choices and choose passages in all terminal blocks. On the resulting q true paths all visited blocks of the **same** depth have disjoint intervals in edges, sharing at most consecutive endpoints. Different initial chains can be alternated on their concatenation in the version with shared joints. Even their whole tested blocks have no other intersection, by the same descent. Thus §2 gives at most \(4r\) splitting blocks at any one price \(P=2^j\) at this depth in a realization. Writing S for the number of splits, we get
\[
        \mathbf E S\le \sum_{i\ge0,\ j\ge1}
                \min\{4r,4v\,2^{-i-j}\}\ \ll\ \Phi(v,r).        \tag{4}
\]
To see the last bound for \(r>0\), sum first over \(i+j=s\), with s pairs of indices, through \(s=\lceil\log_2(v/r)\rceil\) and then sum the convergent tail. When \(r=0\) there is no failure. The logarithms have no dependence on the unknown minimum other than through the actual v and r.

## 5. Consecutive successful pieces need not pass together

In each visited chain take each maximal run of individually passing blocks, bridges included. Partition that run from left to right into longest passing consecutive groups, testing the **whole** group with all its eligible intermediate joints. Single blocks were available. There are at most \(q+2S+J_0\) runs, where \(J_0\) counts the failed blocks at which we stopped. Indeed at most \(q+S\) chains were visited, with at most \(S+J_0\) interruptions. Also \(J_0\le\sum_{\rm stops}h_U\) by the stopping rule.

Pair the first two resulting groups in each run, then the next two, and so on. The union in each pair failed by the longest passing choice. This statement needs no monotonicity of a failure under changing the ends. In the entire realization these union tests are on disjoint intervals up to endpoint joints, **even across different depths**. A group at one level is never split, so every later group in that chain's descendants lies inside a different block. The extra restorations at internal joints of each union are unique to that union. Hence the paired tests have at most \(4r\) openings at each fixed price, and their total price is \(O(v)\) by alternation and disjointness off Y (each price is at least two). Summing \(\min(4r,O(v)2^{-j})\) over \(j\ge1\) shows that the number of pairs is \(O(\Phi(v,r))\). Thus the expected number of **groups** is
\[
                   O(q+\Phi(v,r)+\mathbf E J_0).
\]

For (2) the last term must be handled without multiplying a spread charge by A. Make the following refinement to that count. Include every failed stop U with the tested pairs in the preceding disjoint list. Stops too have no children. Their whole supports and the pairs' supports have only the same permitted joint intersections. Thus in fact \(J_0=O(\Phi(v,r))\) in every realization, independently of the size of A. The sum of the selected costs at those stops is still charged to \(2\sum h_U\). This proves the required group bound \(O(q+\Phi(v,r))\).

At each final group apply (1) using the **actual** internal bivalents there. The missing count is at most the marks on its blocks and its set-aside internal joints. No marks were charged on a loss of many incidences at one pole. Sum over groups and stops. The true paths produced have total length at least \(b-h\) in every realization. Taking expectations and using (3)–(4) gives (2).

## 6. A consequence for a weak vertex cut

Take an actual cut Y in a graph of strict comparison order. In q components off Y prescribe any different terminal pair per component. Keep the genuine through core in each. Its omitted components have a single joint. Charge a hanging component with a lost open star at most once to a site low in the original graph, and count the original low sites on the cores too. Every remaining internal bivalent either has an edge to Y or has a hanging component attached there. Such a component sees Y, since a complete component behind the joint alone would contradict strict comparison, pruning a leaf at the joint if necessary. Choose a direct edge when available, otherwise one such component with its actual joint and Y incidences. These are legitimate private parts. In particular if d denotes the original low count within the q components, \(k\le d\). No degree bound at Y is needed.

For example let the total maximum b be polynomial in the host order v, \(h+d=o(b)\), and \(q+r\le b v^{-\sigma}\) for fixed \(\sigma>0\). A choice of parts all satisfying the fixed hybrid test is impossible. Even allowing a varying cap, (2) shows that for a sufficiently small absolute c, a positive multiple of b different internal joints must have no eligible part whose maximum is at most
\[
                          \frac{c b}{q+\Phi(v,r)} .
\]
Indeed charge all failures as k and apply the varying-cap form of (2). The same conclusion holds for internal circumferences with the corresponding logarithmic factor. This gives a polynomial price demand at many **different private locations**. It does not show that the entire cut has small spread on prescribed pairs or that the selected parts have small maxima. If there are many components, the cut is paid for on their union, without multiplying r by q.

[Controls](path_folds_check.py) and [receipt](path_folds_check.txt) check the two-contact substitutions, split and depth charges, and necessity of retesting whole groups. These are finite controls of the argument.
