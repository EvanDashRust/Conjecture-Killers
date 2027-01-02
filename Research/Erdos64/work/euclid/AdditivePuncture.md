# Paying once for each lost label in a finite price test

2 January 2027 UTC. This strengthens [FinitePuncture](FinitePuncture.md). The proof uses two **resolutions** of that construction. We assign a small positive mass to the sites of the larger packing. This keeps its total cost linear in the number of distinct exterior vertices. A spread estimate and a minimum estimate will use disjoint parts of this same budget.

## 1. Statement

Take a simple dyadic-free graph X of order at most the numerical one-defect cutoff N. Let F be a subgraph with distinct poles, 2-connected on adding their edge or a single edge. Let \(S\subseteq V(X)-V(F)\) have size s. At all but z internal sites, require degree at least three using just F and the actual edges to S. In particular a single exterior vertex may be responsible for arbitrarily many open bivalents. Write k for the number of distinct through lengths in F and m for their maximum. Then
\[
                 \boxed{m\le 10^{4000}(k^{300}+s+z).}          \tag{1}
\]
The constant is intentionally large. Both the power and the coefficient are effective and independent of N. There is no input from an expansion, interval, quantitative rank or Broken Chain assertion. The numerical cutoff enters as in FinitePuncture. No conclusion is asserted for a hanging part omitted without counting its lost stars.

Thus, in a sequence of such tests, \(s+z=o(m)\) implies \(k=\Omega(m^{1/300})\). A loss such as \(m/\log m\) is allowed. For several independent tests one can also sum (1) when the **distinct** exterior vertices charged across the tests have a controlled total with multiplicity. Merely taking the size of their union is unsafe.

## 2. One measure, fixed before any choice of route

Use the notation \(L(j),P(j),Q(j),A(j)\) in FinitePuncture at parameter j and put
\[
       \Lambda(j)=1+8A(j)+16A(j)^2,\qquad
       H=4+\lceil\log_2\Lambda(k)\rceil .
\]
Use its two-round marking construction first at parameter 1 and independently at parameter k, in the **whole** F. Include the z exceptions and the four order payments both times. The resulting two sets \(U_1,U_k\) each have size at most \(4+z+s\Lambda(j)\) at their respective parameters. Give every site in \(U_1\) mass one, and every site in \(U_k\) mass \(1/\Lambda(k)\), adding on overlaps. In particular
\[
           w(F)\le 8+2z+(1+\Lambda(1))s
\]
where w counts mass on **internal** sites only. The mass of the internal sites of any occurrence never exceeds that of its parent, and the masses of immediate children sum to at most the parent's mass. The unused budget at a split includes its skeleton's internal vertices.

Two simultaneous consequences are needed.

* A through subnetwork of constant price formed by an occurrence or a contiguous nonempty run at a series node has price at most \(c(1+w)\), with \(c=10^{800}\) and w its own interior mass. For this apply §§3–4 of FinitePuncture to the subnetwork with the **already chosen** smaller marks. Its interiors keep every F incidence, including the incidences at joins inside a run. The maximality conditions of the global packing suffice for every open test there. If it has no internal mark, the four global order payments leave at least two absent vertices, even when both poles are marked. The small case when all sites of F were marked is immediate. Thus the same proof gives \(1000 Q(1)(1+w)\), below the stated bound. A run retains its serial decomposition or is just one child.
* An occurrence of j prices, \(j\le k\), with w zero has \(m'\le10^{400}j^{300},\ d'\le10^{400}j^{298}\), where \(d'\) means its minimum. Indeed §3 of FinitePuncture first gives \(m'\le P(k)\) for **all** occurrences disjoint internally from the large marks. Their path tests are therefore within the large cap by the same argument there. Now apply [PolynomialMarked](PolynomialMarked.md) at the actual j, with no exceptional interiors. A weight that is positive even on a site of the large packing alone is needed here.

For checking the constants we may use
\[
 L(j)\le10^{185}j^{134},\quad
 \Lambda(k)\le10^{2100}(k+2)^{1736},\quad
 H\le20000(k+1),\quad \Lambda(1)<10^{2930}.
\]

## 3. The two targets

Fix the original k, even in tests with smaller counts. Write
\[
 D_j=10^{1200}((k+1)j^3+j^{298}),\qquad
 M_j=10^{1202}((k+1)j^5+j^{300}),\qquad C=100c .
\]
At each occurrence of j prices, with minimum d and maximum m and open mass w, we claim
\[
                          d\le D_j+Cw,\qquad m\le M_j+Cw.      \tag{2}
\]
Induct on j at all occurrences, proving the first bound throughout a given j before the second. The constant case is §2. Use the usual decomposition of [CleanPrices §§2–3](CleanPrices.md) including the uniqueness of a saturated child at a rigid node. In this proof saturated means having the parent's price count \(j\ge2\). Such a child carries the entire price set after translation. The width \(m-d\) is unchanged on descent to it.

On any skeleton route of a j-node using only children of smaller count, the variable children have counts \(2\le j_i\le j-1\) with \(\sum_i(j_i-1)\le j-1\). For \(T=D,M\) we have
\[
                      \sum_i T_{j_i}\le T_j(1-1/j).            \tag{3}
\]
Indeed for \(j\ge3\) the largest possible sum of powers of exponent \(a\ge3\) is at most \((j-1)^a+2^a\) by moving the increments to the cap as in PolynomialClean. This is at most \(j^a(1-1/j)\) by checking the normalized inequality at \(a=3\), where \(2j^2-3j-7\ge0\), and then increasing a. At \(j=2\) the list is empty.

Constant traversals along such a route can be charged in at most \(L(j)+j+1\) pieces. Use [InteriorAlphabet §3](InteriorAlphabet.md#3-no-scale-loss) with one actual price per link in a rigid skeleton, use the intervening runs between variable children in series, and use a single link in parallel. The interiors counted by these pieces are disjoint from each other and the variable links. In particular any node without a saturated child has
\[
                   m\le M_j(1-1/(2j))+Cw.                      \tag{4}
\]
Take its greatest route and apply (3) to the variable maxima and §2 to the constants. On **any** route with only smaller counts the choice of variable minima costs at most
\[
                  D_j(1-1/j)+c(L(j)+j+1)+Cw_{\rm used},        \tag{5}
\]
where only the used pieces' interior masses are needed. The following margins suffice here and below:
\[
 c(L(j)+j+1+2H+8)\le D_j/(4j),\qquad
 D_j+4c\le M_j/(2j).
\]

## 4. A minimum route, with disjoint amortization

Start at any j-node. Stop immediately at mass zero by §2. Stop also whenever a route with no saturated child exists, using (5). This includes every rigid node, since the parent marker and at most one saturated link can be deleted without disconnecting its skeleton. In a parallel node a smaller alternative suffices.

The only other possibilities are as follows.

1. In series there is exactly one saturated child. All other links are constant by sumset addition. Continue into the saturated child and pay the two constant flanks at most \(2c+c w_{\rm flanks}\). Empty flanks have no cost.
2. In parallel all children have count j. Descend into one of least mass, at most half the incoming mass. Pay no route length at this move.

This process terminates in the finite tree. The number of series moves is at most the number of parallel moves plus one by reduction. At a parallel move with entering mass greater than one at least one half unit of mass is **discarded** in the other branches. At smaller entering mass there are at most H further parallel moves, since the least positive site mass is at least \(1/\Lambda(k)\). Thus if r is the total discarded mass at the larger parallel moves, the costs \(2c\) per series move sum to at most \(4cr+2c(H+1)\). These discarded sites are disjoint from all the charged flanks and from the terminating test. Paying (5) there or using §2 proves \(d\le D_j+Cw\). This argument uses no minimum estimate at count j except at a zero-mass occurrence.

## 5. Paying for the spread away from that minimum

Starting at the j-node, first pass through a saturated series node if present, paying at most \(2c+c w_{\rm flanks}\). There cannot be two successive such moves. If the resulting node has no saturated child, (4) ends the proof.

Otherwise we are at a parallel or rigid node with a saturated child f. For the **width**, descend through f and then follow any saturated chain until a first unsaturated j-node g. Widths agree all the way and (4) bounds this width by \(M_j(1-1/(2j))+Cw(g)\).

For the **minimum at that same parallel or rigid node**, exhibit a route avoiding f. At a rigid node use (5) in the skeleton after deletion of f, using uniqueness of the saturated link. At a parallel node choose any other child. If it too is saturated, use the already proved §4 on that child. Otherwise use (5). These give at most \(D_j+Cw_{\rm other}\) using only mass outside the interior of f. Thus the sum with the width charge and the possible leading flanks costs at most \(M_j+Cw\) as claimed. Although the two routes need never be present together in a single traversal, the two payments are disjoint in the **actual decomposition**.

This proves (2). Apply the mass bound of §2, \(M_k\le 3\cdot10^{1202}k^{300}\), and the stated bound on \(\Lambda(1)\) to obtain (1).

## 6. Boundary of the conclusion

The proof would fail if the width and the minimum used the same damaged descendant, or if a child that merely carries one very long price were called saturated. At a terminal series run one must preserve the incidences at its internal joins. A parallel branch's two poles can have many omitted incidences, so none of their mass is used for that branch. The argument allows any arrangement of repeated exterior labels, but a vertex of F reached only as a hanging excursion cannot simply be kept when the completion hypothesis fails. A separate reduction for this case is still needed.
