# Charging exterior vertices once in a price count

2 January 2027 UTC. This applies [CleanRate](CleanRate.md) to a true terminal support with few outside names, even if deletion of those names produces linearly many low sites. The authorization to add an apex in a comparison is local and checked below. There is no simultaneous claim that a new path through this apex would lift.

## 1. Statement

Take the actual 2-connected one-defect vertex minimum H of order n and the two uniform disjoint-path and all-boundary-name bounds with exponents \(\delta,\theta\) in [SupportDamage §1](SupportDamage.md#1-the-support-estimate). Let Y be an actual subgraph with different poles p,q, completed to a 2-connected graph by adding pq if necessary, with at least three vertices. Let Z be z designated sites of Y, and S a set of s exterior vertices disjoint from Y. Every site of Y off Z must keep every H incidence except possibly those going to S. Thus Y can in particular be induced, with all its exterior contacts in S. Write v for its order and k for the number of different p,q path lengths in Y, ignoring the direct edge.

For absolute constants A,B depending only on the fixed inputs,
\[
                 v\ \le\ A\exp(\exp(B k))\,n
             \left(\frac{1+z+s\ln(2n)}{n}\right)^{\delta^2\theta}.
                                                               \tag{1}
\]
Consequently, at \(v\ge c n,\ z+s\le n^{1-\epsilon}\) with fixed \(c,\epsilon>0\), we have
\[
                                k=\Omega_{c,\epsilon}(\ln\ln n).
\]
When only a sublinear count of exterior names is known, the same argument with the more precise support size in §2 can be used. The displayed implication does not charge one loss for every actual removed neighbor in Y.

## 2. One simultaneous packing

Take a maximal family of simple paths of price \(2^j\), \(j\ge1\), with distinct S ends and all interior vertices in Y, pairwise disjoint on open vertices. Include price two. At a fixed price two paths cannot give the same unordered endpoints, since they would close at twice that price. The projection on S is simple, and any dyadic simple cycle there lifts to a dyadic cycle at the common multiplier. The projection has fewer than n vertices and therefore is 2-degenerate by the strict numerical minimum (otherwise take a minimum-degree-three subgraph). Hence at most \(2s\) paths per exponent and \(O(s\ln(2n))\) in total. We choose one maximal family **across all exponents**. Equal prices were needed only for the projection argument within each price class.

Write J for their open sites. The uniform disjoint path estimate in H gives
\[
                    |J|\ll n\left(\frac{1+s\ln(2n)}n\right)^\delta.
\]
The original H graph is used here. On Y outside J no vertex has two neighbors in S, by the price-two case. If two distinct such vertices have S neighbors, they cannot be joined inside \(Y-J\) by a simple path of length \(2^i-2\) for any \(i\ge2\). Equal S neighbors give a genuine dyadic cycle in H, and different S neighbors give another available packing member. This is a simultaneous rule for arbitrarily many actual labels. A path **through** J was not tested.

## 3. A covered subgraph

Take a connected support K inside Y, completed by pq, containing p,q, Z, J and the original possible defect if present. Include also at least four distinct Y sites (the smaller v case is immediate with a larger A). Use the first p,q passage and then the two-fan construction of SupportDamage §1, so that
\[
         |K|\ll n\left(\frac{1+z+|J|}{n}\right)^\delta
            \ll n\left(\frac{1+z+s\ln(2n)}n\right)^{\delta^2}.    \tag{2}
\]
Here and below set subtraction by a graph is on vertices. The extra initial sites will leave strict comparison room even when a remaining component nearly fills the original host.

Fix an ordering in K and the two increasing tails per site from [ComponentPrices §5](ComponentPrices.md#5-cancellation-in-a-single-family-of-ordered-extensions). For a component C of \(Y-K\), write L for its actual neighbors **in K**. There are at least two. By construction C is a component off \(V(K)\cup S\) in H, with every original incidence retained to these names except at S in the Y test. In particular \(Y-K\) has no additional ordinary neighbor through a missing edge to Z. A proper C path between different names in L is priced in Y and extends with the two corresponding K tails. Every translated choice lies in the same k-element set.

## 4. A pair of consecutive labels

Take consecutive a,b in the L order, and let P be a longest proper a,b passage in C of price M. Count the P positions with an off-P approach through C to a third label of L. The two-price cancellation in ComponentPrices §5 uses no degree input and bounds the union of all these positions by \(2k^2\).

Keep P, all its chords except a direct ab edge, and every component off P in C with **no** contact to a third label of L, retaining all its actual edges to P. Call this test F. We check 2-connectivity after adding ab directly, since some other parts of C could attach at just one joint when all third labels are omitted.

A component of \(C-P\) touching no third L label must attach at two different P positions, because otherwise its only exit in \(Y+pq\) would be a cutvertex. Delete a site inside this component. Every residual piece still reaches P, since it cannot reach a third label in K and \(Y+pq\) is 2-connected. Thus adding the whole component preserves 2-connectivity of the completed P cycle. The argument applies to each retained component independently. It is this direct test that is used, without a hypothesis on other parts of C.

Block the two poles a,b. Take as exceptions the at most \(2k^2\) positions paid above. At every other internal position and every retained site off P, the only possible omitted H incidences lead to S. The original low site is in K if present. Hence each nonexceptional internal bivalent was adjacent to S. As a,b are blocked, a path tested between these sites stays off J. Section 2 gives every required clean distance exclusion. This need for the two blocked poles is real. They might be sites of the packing itself. Also \(|F|+1\le |C|+3<n\) since K contains at least four Y sites and C is disjoint from K.

Every terminal passage of F is an actual proper a,b choice. Its number of prices is at most k by adding the **same** two K tails. [CleanRate](CleanRate.md) gives
\[
                         M\le J_* = 2^{10000k}(2k^2+1)^{100}.
\]

## 5. Counting all sites

For every v in C there is a proper passage through v between two different L sites. Indeed take two disjoint approaches to K in \(Y+pq\), stopping at the first K sites. The formal edge cannot occur before a first hit. The equivalence-class argument of ComponentPrices §5 therefore gives **consecutive** L sites admitting such a passage.

Count these sites in the actual minimum H, at the deletion \(V(K)\cup S\). Even though other exterior labels in S may be present, each such consecutive K pair has maximum proper price at most \(J_*\) in its true component. For this assertion, the proper paths between those particular labels have nonempty interiors in C and cannot use intermediate S sites. The incidences at C were all kept in Y except to S. Thus no new competing price was gained by restoring the full set of labels in H.

Apply the all-cheap-pairs volume bound [Archimedes §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/SaturatedPairGeometry.md#3-a-stronger-simultaneous-price-and-volume-test) with the **full** list at each C. Every site is counted. Sum using input 2 and (2), noting \(J_*=\exp(O(k))\). Adding the K sites gives (1), with the case \(1+z+s\ln(2n)\ge n\) immediate.

## 6. The remaining losses

This applies unchanged to a chosen support with many omitted incidences **directly to a small exterior set**. If a larger connected side has to be trimmed to its p,q block, components lost at a single joint can each introduce a new degree loss at that joint. The joint need not itself see any of the original exterior vertices. Include the set of such joints in Z, or prove a different test. A long activation through one of those hanging parts would not necessarily keep p,q access.

An implication for the high-load branch of CoreProduct is now precise. For a linear requested list and power-small K, if either trimmed p,q side has \(o(\ln\ln n)\) prices then it must have \(n^{1-o(1)}\) different attachment sites of omitted branches. Merely having many edges directly into the missing K labels is insufficient. Here the side before trimming is induced on its selected whole components and K portions. Any original incidences omitted from K sites themselves may be paid in Z at cost \(|K|\). Each attachment charged gives an actual separate hanging part. As before no independence between passages on one given side is asserted.
