# Paying internal connection trees and actual proper distances by cycle rank

2 January 2027 UTC. The free-pair signed comparison charges different crossing phases. Here a binary projection protects the **internal** sites of the routes. It uses the [connected quotient theorem](expander_quotient_support.md#1-the-support-bound) at its stronger exponent, with the [guarded convention](radial_uniform_turn.md#4-uniform-inputs-to-the-quotient-estimate). This complements the [exterior estimate](exterior_forest.md) and the [aggregate proper distances after deletion](radial_label_metric.md#4-actual-proper-distances-after-a-common-deletion).

## 1. Prescribed physical connections inside each component

Let X be simple, dyadic-free, 2-connected, of order \(n\le2N\), with z sites below degree three. Take pairwise edge-disjoint subgraphs \(F_i\) with labels \(L_i\) and disjoint open interiors. Each consists of a nonempty connected open set, retaining **all its X incidences**, with the exterior neighbors as the actual labels and no edges between labels. Each list has at least two labels. Outside connections in this note are in the graph with all open sites of the particular \(F_i\) omitted. We make no demand between labels in different outside components.

Write \(\tau_i\) for the minimum number of edges of a forest in \(F_i\) connecting every two labels that are connected outside \(F_i\). Write
\[
          h=\sum_i(|L_i|-1),\qquad
                   q=1+1/(1-\delta),\quad b=1-1/q ,
\]
with \(\delta\) the guarded disjoint-path exponent. Then
\[
                   \boxed{\displaystyle
            \sum_i \tau_i\ll z+n^{1/q}(h\ln(2+n/h))^b .}        \tag{1}
\]
Here and below use zero for the nonlinear term at zero rank. This counts simultaneous physical connection costs, with no requirement to use two different transitions of one component on a final cycle.

Project the binary cycle space onto the parity at each label of its incident edges in each \(F_i\). The full-star assumption ensures that the coordinate sum in each i vanishes, giving rank at most h. For an outside-connected pair x,y, take a simple **proper** x,y path in \(F_i\) and a simple outside path. They form one cycle since their only common sites are x,y. A preimage of that cycle's projection in any surjective support, restricted to \(E(F_i)\), has only x,y odd. Thus its support contains an actual x,y path in \(F_i\), potentially using intermediate labels. Taking a spanning forest of the union of these restrictions suffices for all the required connections. Every used edge is cyclic in the chosen support, even if it is a bridge in the individual restriction. Since the \(F_i\) edge sets are disjoint their costs sum to at most the cyclic edge count. The cited theorem proves (1).

If the rank exceeds n, the argument still applies by using the whole graph. At \(h\ge n\) the right side is of order at least n. The hereditary linear edge bound at \(n\le2N\) follows by splitting into five nearly equal classes, since each pair of classes has strict order for \(N\ge12\), and hence is 2-degenerate. Bounded N needs just simplicity.

## 2. An incidence count sufficient for prescribed proper pairs

For a chosen outside-connected pair \(x_i,y_i\) in each region let \(d_i\) be the shortest **proper** length in the region for that pair. A short path visiting a different label does not in general give a short proper one. In the graph on the open sites and just \(x_i,y_i\), give each vertex its distance from \(x_i\), truncated at \(d_i\). Write this coordinate as a. For another label u write \(s_i(u)\) for the number of **different** values of a at its ordinary neighbors in \(F_i\). Put
\[
                  h'=\sum_i\left(1+
                         \sum_{u\in L_i-\{x_i,y_i\}}s_i(u)\right).
\]
Under the same full open-star hypothesis,
\[
                  \boxed{\displaystyle
       \sum_i d_i\ll z+n^{1/q}(h'\ln(2+n/h'))^b .}              \tag{2}
\]
Neither endpoint contributes according to its degree, even if it is shared by many regions.

To prove (2) project the incidence parity separately for each of those values at u. Keep one coordinate per endpoint as before. The total rank is at most \(h'\) since each region still gives a zero sum. For the proper passage closed by the outside route, only the endpoint coordinates in this region are one. Restore this vector on the support. In its restriction to \(F_i\), split each u into one vertex per recorded value. Every such split vertex has even degree. The two endpoints are still the only odd sites. Thus there is a path between them in this split graph. Extend the coordinate a by the recorded values. Along each edge its change is at most one, so this path has length at least \(d_i\). It might repeat a true label on forgetting the splits. We use only its count of **different true physical edges**, not a path or cycle claim after identification. The same support bound gives (2).

More generally one may provide any integer coordinate on the open sites and two endpoints, with endpoint difference \(D_i\) and 1-Lipschitz on edges among those sites. Use its s values in (2) to bound the sum of \(D_i\)'s. One may also specify **one pair per sublist** with the remaining interiors simply left unused. The outside paths need not be disjoint for different targets.

## 3. Consequences along a rail

For any rail in X, take different components off the rail, with all their incidences. Every pair can use the rail itself as its outside connection. At bounded arity, (1) bounds the sum of the largest full label distances by
\[
              O\big(z+n^{1/q}(t\ln(2+n/t))^b\big)
\]
on every list of t components. Hence for a linear family of components on an m-site rail with \(z=o(m)\), at \(n=o(m^{1+q}/\ln^{q-1}(2m))\) all but a vanishing fraction have **all** full label distances \(o(m)\). The proper minima satisfy the same assertion whenever \(h'=O(m)\) for the tested pairs. In particular no extra hypothesis is needed for two-contact components. This version for proper distances has the larger exponent q compared with (4) of [the common-deletion comparison](radial_label_metric.md#4-actual-proper-distances-after-a-common-deletion), at the price of requiring the stated control at the other contacts.

At \(z=o(m)\), if \(\Omega(m)\) prescribed proper minima are at least \(c m\), (2) gives the alternative
\[
          h'\ln(2+n/h')\gtrsim_c
                        m\,(m^{1+q}/n)^{1/(q-1)} .              \tag{3}
\]
This holds even when the prescribed endpoints include every high-degree hub found by a [large-arm test](shared_fat_growth.md#1-conclusions) on other occasions. For the actual pairs it measures only the **other** labels. A host of order \(n\le m^{1+q-\epsilon}\) would require a total of order at least \(m^{1+\epsilon/(q-1)}/\ln(2m)\) such values at those collateral incidences.

## 4. A warning on the unsplit graph

Take two sites joined by three internally disjoint paths of lengths \(3r+1,2,7\) with r a positive odd integer. This is 2-connected and dyadic-free. The three simple cycles have lengths \(3r+3,3r+8,9\), the first divisible by three and the others odd. Take the long path as open set, u the internal site of the length-two path, and x,y the first and last internal sites on the length-seven path. Then the proper x,y minimum is \(3r+3\) but the full distance through u is four. The exterior joins x to y by a path of length five. This example has many bivalent vertices. It illustrates why even at three contacts the intermediate label cannot simply be forgotten in the metric calculation.

## 5. The exact rank debit

Under the full star assumption and disjoint interiors with no edges between them, h and \(h'\) in (1) and (2) may be replaced by
\[
                      h+1-c(F),\qquad h'+1-c(F)
\]
respectively, where F is X after deletion of all interiors and \(c(F)\) is its number of components, counting isolated sites. To see this, at each tested open region add one temporary center to F joined to its labels by **one edge per projected incidence class**, retaining parallel edges when needed. The new graph J is connected, because the open sets were connected. The possible external edge sets and class parities from X are exactly the even sets of J. One direction follows by parity, and for the other choose one physical incidence per requested class and pair the resulting odd sites inside each connected open region by true paths, adding modulo two. This is only a surjectivity statement. It does not lift a circuit of J as one simple X cycle. The image on the new coordinates therefore has dimension \(\dim\mathcal C(J)-\dim\mathcal C(F)\), giving the formulas.

[Finite projection checks](radial_rank_projection_check.py) and [receipt](radial_rank_projection_check.txt) compare the ranks on 14,843 tests, inspect 45,090 actual parity witnesses after splitting the auxiliary labels and include 24 cases in which the unsplit distance is too short. Run `python -B radial_rank_projection_check.py`.
