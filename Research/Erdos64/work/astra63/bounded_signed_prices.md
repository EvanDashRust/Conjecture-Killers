# A logarithm-free signed price count at bounded contact multiplicity

29 December 2026 UTC. Written consequence of the [unbounded-degree congruence lemma](../shore_push/UnboundedDegreeRigidPoles.md), [site deficit](site_deficit.md) and the bisection argument of [linear ear signatures](linear_ear_signatures.md). We use the [signed count](linear_signed_count.md) notation.

Take a connected simple dyadic-free graph of order at most the [one-defect minimum](terminal_comparison.md) N. Choose a longest simple path P between two distinct prescribed terminals and index its sites from zero to m. Let z count all vertices of degree below three. Write K for the set of attainable savings from m between these terminals, with zero included. Put
\[
                         q=|3K-K|-1 .
\]
Suppose each site of P meets at most \(\Delta\) different connected components off P **having at least three distinct neighboring sites of P**, with \(\Delta\ge1\). There is no bound on the incidence multiplicity from that site into a given component, on the number of chords or two-site components, or on individual degrees elsewhere. Then
\[
                        m\le 40000\Delta^2 q+83\Delta z+1.              \tag{1}
\]
The proof uses a small-gcd test at a component and a sweep in **both** directions before summing contributions of crossing components. It does not infer an independent physical traversal from a signed combination.

## 1. Contacts of a single component

The labels of C, a component off P, are the distinct sites of P adjacent to C. Write k for their number, \(z_C\) for its number of low vertices in the original graph. A full component means \(z_C=0\). Every full component has at least two labels, since otherwise restoring its unique label and pruning it if a leaf would give a smaller one-defect graph. A full component supplies a path of length a power of two (at least two) between two different labels with interior in C. Indeed identify the incident labels. A duplicate gives two. Otherwise the merger has degree at least two, and all other sites are full at strictly smaller order. A dyadic must open at the merger between distinct original labels, for a return to one label was already impossible. This selected path is shorter than its span, since equality would give twice its power.

Use all paths between distinct labels with open interior in C, calling them ears. Every ear price is at most its span, and the difference is an actual saving. We claim:

> If all ear savings are divisible by \(g>8\), then \(k\le 2+17z_C\). At \(k=2\) with C full, no such g is possible either.

At \(k=2\) with C full, the two labels and C alone, using just the edges incident with C, give a two-terminal network whose completion by the terminal edge is 2-connected. Indeed C is connected and any component left on deleting an interior vertex must reach some label, since a nonempty full region behind one joint is impossible by the one-defect comparison. The same is immediate on deleting a label. There are no internal bivalents, so the cited congruence lemma gives at most two vertices, impossible.

For \(k\ge3\), denote the extreme labels by \(a,c\) and take the graph C with the two extremes and all their edges into C. Let T be its terminal core, the union of all \(a,c\) paths. Every component outside T attaches to just one site of T by the block-chain description. For an interior label b no neighbor can lie on T. Otherwise the two tails of a route through that neighbor, each with the edge to b, give ears whose sum exceeds the route by two. Their spans sum to \(c-a\), impossible modulo g.

Take any component U off T, with joint t. It can only see other outside labels among the interior labels b. Fix an \(a,c\) route through t and any b-to-t path internally in U of length e. Appending each of the two tails at t gives
\[
                   2e=0\pmod g,\qquad b-a=e+\ell_{at}\pmod g,
\]
where \(\ell_{at}\) is the fixed prefix length. Consequently \(g_0=g/\gcd(2,g)>4\) divides every such e. **All** labels seen in U are congruent modulo \(g_0\). The joint is internal to T, since C was connected even without the extreme labels.

If U sees such labels, merge them at a single vertex y in the graph of U with t, keeping the edges incident to U. There is no duplicate at y: a two-step ear between different labels could not be divisible by \(g_0\). Nor can a new square occur, **with the following qualification at t**. A square using y and vertices inside U would open between different labels at price four, or have been an original square. A square also using t opens through t, still with interior in C and hence still forbidden. Take the terminal core between t and y. It is square-free and completing the terminal edge yields a 2-connected graph since it is a chain between those terminals. All through prices are divisible by \(g_0\). Its internal bivalent count is at most the number of low sites originally in U. Indeed any loss at such an internal site is charged to a distinct discarded component hanging from it. A hanging component without an original low vertex would be a full region behind one joint, since it sees no restored or merged label. An attachment joint already low is counted just once.

The congruence lemma now gives at most \(17 z_U\) interior sites on this core, with \(z_U\) counting original lows inside U. Every neighbor of y lies in the core, since U is connected and t is attached to it. Different labels have no common neighbor as noted above. Thus U sees at most \(17 z_U\) interior labels. Summing over U proves the claim.

### A proportional saving inside the hull

When C is full, or \(k\ge 40(z_C+1)\), it supplies a saving at least \(\theta S\) **inside** the interval of length \(S=c-a\), with \(\theta=1/30\). Keep all edges at C and all its labels without their P edges. Every simple \(a,c\) path here is a valid substitution, even if it visits other labels, since they lie between these two extremes. Therefore the terminal maximum in this comparison is at most S. If \(S\ge10 k\), at least one original P site is omitted and the [connected site deficit](site_deficit.md) applies with total deficit at most \(2(k+z_C)\le3k\), since the retained graph is connected. Its terminal minimum is at most \((S-1+9k/2)/2<3S/4\).

Otherwise choose a tree on C with one incident edge to each label as a pendant leaf. For \(a<b<c'\) among these leaves, the tree lengths from a to b and \(c'\) differ by at most the tree distance between b and \(c'\) minus two, since their attaching leaf edges are separate. That distance is at most \(c'-b\) by longestness. Hence the \(k-1\) savings from a to successive other labels increase strictly, starting at least at zero. This gives a saving at least \(k-2\), sufficient for \(k\ge3\). At \(k=2\) the component is full and we have the positive power-ear saving.

## 2. A family and its normalized diameter

For every subfamily of retained components, use just P and all edges at these components. Continue to write \(K,q\) for the resulting savings and signed excess count. The endpoints are unchanged. Set full components with \(k=2\) aside for a separate count. Among the others retain all full components and only nonfull components with \(k\ge40\Delta(z_C+1)\). Discarding the remaining nonfull components costs at most \(80\Delta z\) incidences counted once per **label**, regardless of the number of physical contacts at that label. A subfamily has total label count \(e=\sum_C k_C\), with repetitions between components counted.

For every nonempty subfamily \(K\) contains a positive saving, so \(q\ge4\), and by Section 1
\[
                           g=\gcd K\le8 .
\]
Choose disjoint closed hull intervals greedily in decreasing span, discarding intersecting intervals at each step. Every assigned interval is contained in the triple of its selected one about the midpoint. Thus a selected span S accounts for at most \(\Delta(3S+1)\) labels. The proportional savings on all selected intervals can be used together, giving \(\max K\ge\theta e/(4\Delta)\). Consequently
\[
                   \operatorname{diam}(3K-K)/g\ge c e/\Delta             \tag{2}
\]
with \(c=1/240\). This step uses only passage menus on true supports, without bounding the prices by a single common scale.

## 3. A single cut

Split P between consecutive sites. Call a component crossing if it has labels on both sides. For two ears from different components with tips \(x_i<x_j<y_i<y_j\) and savings \(s_i,s_j\), reversing between the inner tips gives a genuine path with saving H satisfying
\[
                     2(y_i-x_j)=s_i+s_j-H\in 3K-K .         \tag{3}
\]
The right side uses zero for the unused positive term.

First count full crossing components. Assign a left label x and a right label y to each. Keep a largest subfamily with both lists injective. By greedy matching it has at least \(1/(2\Delta)\) of the original size.

Order these records by increasing x. At each record compare its **largest** right label with the **smallest** right label among all preceding records. If strictly larger, (3) applies with the earlier x, the current x and the two specified right labels in that order. The resulting positive values strictly decrease as x increases because the earlier minimum never increases. Thus at most q records of this kind occur. In the survivors the right contact intervals lie in reverse order with disjoint interiors. Each earlier interval lies entirely to the right of the later one, allowing equality of their bordering sites.

Repeat with P reversed, using the distinct y labels as running positions. This costs at most another q and orders the entire left contact intervals as well. The ordering is compatible because the fixed labels are distinct and belong to the respective intervals. In the final list take one power ear from each component as in Section 1. Among those staying on the left the individual positive savings can be added independently, giving at least as many nonzero choices as there are ears, by partial sums. Intervals touching only at their common end cause no interference. The same assertion holds separately on the right.

The remaining power ears cross and their spans are nested, allowing common endpoints. Their savings are distinct. Indeed equal savings would make the total length of the two rail gaps equal to the difference of their prices. Joining the two disjoint ears by those gaps gives a simple cycle of twice the larger power. A zero gap just means a common endpoint; if both gaps are zero the two private paths still give a single cycle. This proves there were at most \(5q\) retained full crossing records, hence at most \(10\Delta q\) full crossing components.

Now let b count **all** crossing components, and \(e_*\) their total label count. For each such component choose one right label. Divide components into at most \(\Delta\) lists with these labels distinct. In each list take one record from every left label of every component to its chosen right label. Divide those records into at most \(\Delta\) further classes with their left labels distinct. Use the same scan as in [the one-logarithm argument](linear_signed_count.md#a-single-cut-for-arbitrarily-many-feet-per-component) in each class. For clarity, a strictly raised right end is charged by (3) to at most q records. In the remaining weak prefix minima, each equal-y group uses a single component since the chosen right labels were distinct between components in this list. A group of t records supplies at least \(t-2\) nonzero savings among its left labels by the tree calculation of Section 1. These choices add across the groups since their left-label intervals are disjoint and no component occurs twice on the weak list. Thus the left count over all classes is at most \(2\Delta^2 q+2\Delta b\), and the same for the right count. Hence
\[
        e_*\le 4\Delta^2q+4\Delta b,\qquad
        b\le 10\Delta q+e_* /(40\Delta),\qquad
        e_*\le 50\Delta^2 q .                               \tag{4}
\]

## 4. Bisection

Suppose there is a smallest failing subfamily for \(e\le A\Delta^2 q\), with \(A=10000\). Cut after a median label, counting multiplicities. At most \(\Delta\) records tie there. By (4) the wholly left and wholly right subfamilies have counts \(e_1,e_2\ge .49e\). Their savings sets \(K_i\) add inside K by independent substitution; all their tips are on the specified sides. Their signed sets \(Q_i=3K_i-K_i\) thus add inside \(3K-K\). By minimality
\[
              q_i=|Q_i|-1\ge e_i/(A\Delta^2),\qquad q_i\ge4 .
\]

Translate both sets and divide by the common gcd of their respective difference sets. Label the results \(U,V\) in increasing diameter. By (2) the diameter of V is at least \(.49ce/\Delta\), since the common divisor cannot exceed either individual one. If V has difference gcd greater than one, U meets at least two classes modulo it and elementary addition in each gives \(q\ge q_U+2q_V\). Otherwise the two-summand estimate of [Lev, Theorem 5](https://arxiv.org/pdf/0806.4580#page=4), as used in [the earlier bisection](linear_ear_signatures.md#3-Two-halves), gives
\[
                 q\ge q_U+\min(\operatorname{diam}V,q_U+q_V-1).
\]
Both bounds contradict \(q<e/(A\Delta^2)\). Indeed the latter minimum is at least \(.735 e/(A\Delta^2)\) by taking \(Ac\ge 2\) and using \(q_U+q_V-1\ge 3(q_U+q_V)/4\).

## 5. Two-label components at unbounded multiplicity

Now restrict to the full components with exactly two labels. Keep one component per **distinct left label** and count records by these labels only. For any subfamily of e such records, the diameter estimate (2) holds with \(\Delta=1\). Indeed a selected span S captures at most \(3S+1\) distinct left labels, and Section 1 still gives the same saving and gcd bounds. Across any single cut one sweep suffices. Charge strict rises in the unique right labels by (3). The other right labels are nonincreasing in left-label order. The selected power ears necessarily run between those very labels, hence are nested and have different positive savings. This gives at most \(2q\) records at each cut, regardless of shared right labels. Section 4 applies verbatim with \(\Delta=1\). Reflecting the argument, all distinct labels of such components cost at most \(20000q\).

Finally, the distinct tips of chords on P cost at most \(8192q\) by [the fixed-price theorem](linear_ear_signatures.md), using one chord per left tip and then reflecting. Every internal site of P not already paid by these tips or a retained label is originally low or a label of a discarded component. This proves (1).

## Effect on simultaneous sums

For fixed \(\Delta\), on actual ordinary menus of maximum at most H satisfying this contact condition at some maximizing passage of each term, the [explicit interval loss argument](route_trim.md#an-explicit-interval-loss) now costs \(O_\Delta(H(1+\log\log(4H)))\) at the two ends together. Indeed \(z\le2\) per raw body, every such menu has a unit pair and (1) permits fixed T in the [integer amplification](logarithmic_amplification.md#the-integer-argument). The initial seed there still uses \(O(\log\log(4H))\) packets. The same works at any fixed number of low sites with a unit pair available. These are written consequences of the cited results, not proof-assistant verification. The cut proof uses bounded multiplicity among components with at least three distinct labels, both to thin the lists and to estimate the normalized diameter per incidence. Section 1 alone has no multiplicity assumption.

The [small physical controls](check_bounded_signed_prices.py), run with Python 3.14 and [captured here](check_bounded_signed_prices.txt), enumerate pairs and triples of private stars or joined stars on short paths, filtering by cycle lengths and actual terminal maximum. No three-star instance at the selected size survives the filters. A separate check uses triples of private weighted power edges with possibly repeated right endpoints, which audits the sweep without a full-degree assumption. These controls do not test the cited comparison theorems.
