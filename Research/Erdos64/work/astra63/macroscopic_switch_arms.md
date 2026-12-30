# No dense bank of bounded-step arms to an opposite occupied arc

30 December 2026 UTC. This combines [return entropy](switch_hub_entropy.md), [fresh donor colors](donor_color_entropy.md), [spread labels](occupied_tail_spacing.md), [clipped path bills](clipped_routes.md) and the [comparable-price incidence bound](donor_forest.md#3-a-direct-access-bound-at-each-price-scale). No raw interval test or uniform bound on arm **prices** is imposed.

## 1. Statement

Take the qualified rigid opening and maximum mixed-score rim C of [the ladder estimate](mixed_score_ladders.md). Take a switch path with independent actual two-unit changes and regular contacts as in [occupied switch hubs](occupied_switch_hubs.md). Its midpoint length is \(O(M)\). Suppose the contacts occur at distinct logical sites of a rim arc A in its order, with midpoint coordinate differences bounded by a fixed multiple of the corresponding **forward logical** distances on A. This holds in particular when the steps group intervals of the original rim, each using at least one logical edge.

Each contact has an arm to one of \(h=o(M)\) actual labels **on C outside A**. Each arm is a proper logical C-ear of at most g logical edges, g fixed, with its full private slot choices. Require private supports except for repeated labels, and require all open arms to miss the entire switch path support and all labels. The labels themselves may lie inside the switch support. For example a second rail may have been used for some switch alternatives, with an arm ending at a site on that second rail.

**Then the number of contacts is \(o(M)\)**. In particular the conclusion holds for any family with shorter cyclic spans at least \(\epsilon M\) and regular switch positions in rim order as above: split the rim into constantly many arcs shorter than that span and restrict to each source arc in turn. In a positive-density denial the order N is infinite, so the fresh comparisons on the actual arm poles are licensed. All prices below are physical, except for specifically stated score or logical distances.

The proof uses the arc separation only at the final installation. The earlier conclusions about isolated contacts and the distribution at one label remain valid for occupied labels anywhere on C, after discarding starts which are labels and splitting the source arc into pieces shorter than half of C. We do not charge the other labels as deleted physical sites during an installation.

## 2. The incidence bound with different arm prices

We first record a detail of [the entropy proof](switch_hub_entropy.md#3-counting-contact-scales). Let each contact carry its own chosen arm of price \(a_i\). These prices can vary arbitrarily within a label. Retain the same phase restriction and require the contacts to be on the same side of an occupied hub within the switch system, as in [the occupied proof](occupied_switch_hubs.md). Call a shortcut between contacts of label y cheap if
\[
                         a_i+a_j\le\theta |x_i-x_j|,
\]
where the x's are midpoint coordinates and \(\theta=1/(1000A_0)\) with \(A_0\) the constant in the regularity condition. Count at most one incidence per contact and dyadic distance class \([r,2r)\) with such a mate. The total count is \(O(M)\).

Here are the changes to the two entropy arguments. Use the actual chosen prices, and in a direct insertion to an occupied hub charge the actual single-arm price and at most twice the gap at that hub. For the large-gap cutoff in [the occupied proof](occupied_switch_hubs.md#3-paying-the-escaping-witnesses) use the incidence threshold \(\theta/2\) if necessary, so \(a_i\le\theta d/2\) for a witness of length d. Equivalently, perform the coverage optimization with threshold \(2\theta\) and count witnesses at \(\theta\), reducing the initial \(\theta\) to \(1/(2000A_0)\) in this convention. The latter convention is used below; the pair candidates in the optimization are all shortcuts of price at most \(2\theta\) times their span.

The argument bounding the number of charged contacts of the parent label z now works separately at scale r. Every counted contact there has price at most \(2\theta r\). Its class on a w-length interval therefore has \(O_{A_0}(w^{1-\alpha}r^\alpha)\) possible contacts by the one-label estimate on just those arms of price at most \(2\theta r\). Sum geometrically over r at most w to get \(O_{A_0}(w)\).

In the analogous last charge for a selected label y the contact positions were covered by boundedly many intervals of length \(O(l_y)\), where \(l_y\) is its selected length. The same cover works. Indeed the two candidate contacts being compared there each have price at most \(\theta\cdot 2l_y/\xi\), by the replacement inequality bounding their respective witness spans. Hence if their separation exceeds \(2l_y/\xi\), their same-class shortcut is certainly eligible on price, as required for the replacement test. The direct case in the occupied proof already confines them by their distances to the hub's coordinate. Apply the one-label estimate at each r and sum up to \(2l_y/\xi\), for cost \(O_{A_0}(l_y)\). All uses of the exterior incidence bound on flanks in the occupied proof now use the preceding exterior version with different prices. These are the only changes. No assertion of a common arm diameter was needed in the coverage drop or in the greedy parent selection.

## 3. Few contacts per label on every upper price bound

Suppose the statement fails and there are \(\Omega(M)\) contacts. Denote each arm's maximum true price by \(p_i\), and put \(P_i=\min(p_i,M)\). Take any one realization at price at most \(p_i\) in Section 2. Discard at most \(\epsilon_0 M\) contacts so that each remaining one has at most k cheap distance scales, k fixed in terms of \(\epsilon_0\). Call these contacts regular for scales. The parameter \(\epsilon_0>0\) will be small relative to the putative positive fraction.

Uniformly over labels y and thresholds \(D\to\infty,\ D\le M\),
\[
      \#\{i:\ i\text{ regular for scales},\ y_i=y,\ P_i\le D\}
                                                            =o(D).     \tag{1}
\]
Indeed for \(D<M\), contacts of each phase on one side are covered by at most \(8^k\) intervals of length \(4D/\theta\). To see this, repeat the eight-child splitting of [the entropy lower bound](switch_hub_entropy.md#4-the-entropy-lower-bound) on just this set until each interval has at most that length. Every split contributes a distinct cheap scale at each contact below it. Thus every leaf has depth at most k. At \(D=M\) use the whole axis of length \(O(M)\).

If any one interval held \(\Omega(D)\) of the indicated contacts, restrict the switch path to their hull. Their original label is now just one hub, which may be occupied. At \(D<M\) the actual maximum is at most D; at \(D=M\) it is \(O(M\log^C(2M))\) by [nearly linear prices](nearly_linear_prices.md) and the constant logical length. In both cases the [color inequality](donor_color_entropy.md#1-the-setting-and-conclusion) gives a contradiction: its left hand side has order \(\log D\), the right hand side is \(O(1+\log\log(2D))\). This proves (1).

## 4. Isolated contacts

In the main statement where the labels are outside the source arc there is a shortcut to the class label count below. Use the complementary arc of C as a second path and choose one representative per occupied label in a true price class. The [extra-contact bound](extra_touch_crossings.md#1-a-finite-count) gives \(O_g(1+M/D)\) such labels directly and \(O_g(1)\) above M, since all arms are proper between these paths. Thus one can use all isolated contacts in every class without the one-largest discard or the spread-label argument. The proof below gives also the variant with labels anywhere on C up to the final installation.

We may discard \(o(M)\) contacts so the \(P_i\) tend uniformly to infinity, by the [occupied entropy estimate](occupied_switch_hubs.md#1-statement) on all arms with bounded true maximum and a slow diagonal. For convenience subdivide the source arc into two if necessary so it has at most half the sites of C. All counts below are made in such a piece, suppressing any lost indices. Fix an arbitrary \(\lambda\ge1\). Call a remaining scale-regular i isolated if it has **no** other remaining scale-regular contact j at its own label with
\[
                P_j\le P_i,\qquad |x_i-x_j|\le P_i/\lambda .
\]
Two isolated contacts of one label are separated by more than \(\max(P_i,P_j)/\lambda\) in midpoint distance.

First discard all isolated contacts with \(p_i\ge T=\lceil M^{.95}\rceil\). Each has a slot of price at least \(T/g\). Their labels number \(O_g((1+M/T)^2)\) by choosing one representative per label in the [return-core cut](clipped_routes.md#4-global-physical-consequences), at cutoff \(T/(2g)\). There are \(O_\lambda(1+M/T)\) isolated contacts per such label, so this loss is \(o(M)\).

Of the other isolated contacts remove the largest remaining one per label, costing at most h. Each still counted contact with \(D\le p_i<2D\) now has a different isolated contact of at least this price (possibly the just removed one), both below T. Their logical score is at least D. The cyclic score separation of the origins is \(\gtrsim D/\lambda\) by the forward-distance hypothesis and the half-rim restriction, so for large D this label is spread in the sense of [the upper tail count](occupied_tail_spacing.md). Consequently the number of labels occurring at this scale is \(O(MD^{-1/100})\), with no extra h term. Every such arm contains a nonbare slot since g is fixed.

Realize the rim at its true minima, of total cost \(O(M)\). Cut the source arc at these scale labels if any are present. Subdivide the remainder into bins with internal cost at most \(\eta D\) in this realization, and midpoint extent among the listed origins at most \(D/(2\lambda)\). Here \(\eta\) is a sufficiently small positive constant. The number of bins is \(O_{\lambda,\eta}(M/D+MD^{-1/100})\). For the second subdivision, group consecutive listed sites greedily by their midpoint coordinates and use their actual disjoint rail hulls. There is at most one isolated contact of a given label in any bin.

The simple bipartite incidence graph on these bins and labels has bounded circumference by [the direct price-scale argument](donor_forest.md#3-a-direct-access-bound-at-each-price-scale). Indeed an arm on at most g logical edges has summed unit cost at most the number of raw terms plus g. Its true price margin and excess cardinality are therefore bounded below by a positive fraction of D for large D, by exactly the slot sum calculation there, with any bare contribution at most g. Any simple projected cycle has disjoint physical turns in its bins, visits each receiving label just once and allows all choices on its arms. The number of isolated contacts in the scale is consequently \(O_{\lambda,\eta,g}(MD^{-1/100})\). Sum over dyadic D from the uniformly growing lower bound. This proves that all isolated contacts together cost \(o(M)\).

## 5. Installing the repeated contacts

For every nonisolated contact i choose one mate j from its defining condition. Use the closed interval between them as its proposal, with value \(P_i\). Select greedily by decreasing value, allowing neither intersection nor repeated label. A selected interval of value D blocks at most \(O(1+D/\lambda)\) origins by intersection, because all later intervals have diameter at most \(D/\lambda\) and integer positions are distinct. It blocks only \(o(D)\) more origins by its label, by (1). The \(o(D)\) is uniform for fixed k and \(\lambda\).

Now use that all the labels lie outside the source arc. On the simple logical path consisting of that arc replace the disjoint selected intervals by the two corresponding arms through the chosen label. This is one simple path, by privacy and nonrepetition. In particular every selected first arm is a disjoint portion of that path. The [clipped bill](clipped_logical_distance.md#1-statement) gives
\[
                             \sum_{\rm selected} P_i=O(M).
\]
Only this last comparison uses whole arm maxima on the new path. The total number of nonisolated contacts is at most \(O(M/\lambda)+o(M)\) with an absolute leading constant at the fixed opening parameters. Take \(\lambda\) large after choosing the initial density and \(\epsilon_0\). This is the required contradiction.

The argument uses neither an absolute upper bound for M nor a quantitative convergence rate of the \(o(D)\) in (1). It leaves open dense contacts without a genuine regular switch path and families in which the labels cannot be avoided on one common logical path carrying the origins.
