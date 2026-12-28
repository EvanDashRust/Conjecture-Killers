# Repeated visits cannot defeat the price assignment

This finite argument replaces the parity-join cutoff for [band prices](band_prices.md) by a bound in terms of the **number of components** and one path length. In particular a component with arbitrarily many contact points need not pay for all its pairings. The proof first fixes prices on simple quotient circuits and then treats simple physical circuits that visit the same component many times.

Keep the notation \(G,F,L,Q,W,P,l,a\) of that note. Let \(n=|V(Q)|\) and let h be the maximum length of a simple path in one component of L between two incidences of F. Include the zero option for coincident sites. Put \(h=0\) if there are no such paths. This is a bound only on the cost of **one turn**, however many times a component might be revisited.

**Theorem.** If \(W\ge24nh\), there are real coefficients \(p_e\) on F such that for every simple circuit C of G meeting F, with \(A=F\cap E(C)\),
\[
                  D_C=p(A)=\sum_{e\in A}p_e .                   \tag{1}
\]
Here \(D_C\) is the power strictly below its full interval. Thus \(r_e=p_e-l_e\) satisfies both estimates of [band prices](band_prices.md), without any further gap test. There is no upper bound on parallel multiplicity, the number of loops of Q or the sizes of the components of L. The \(p_e\) are arithmetic coefficients, not individual physical lengths.

## Thin the simple quotient before rounding

When \(h=0\) there is no circuit meeting F by (4) of the price note. Suppose \(h>0\). Every simple projected circuit A of Q with k links, including a loop or parallel pair, lifts with unit cost \(y\le kh\le nh\). All its lifts have the same band \(D(A)\), a multiple of P with
\[
                     0<D(A)-l(A)<kh .                           \tag{2}
\]
Indeed apply (4) of the price note to each lift, and use \(P\ge W+2\). Also \(D(A)\ge w(A)+2\). Consequently each edge e of a projected circuit has \(a_e<nh\) by (4), hence \(l_e=w_e-a_e\ge W-nh\).

The underlying simple graph of Q has no subdivision of a four-clique. Otherwise use a spanning tree inside each visited component of L. In an internal visit take the tree path between the two contacts, and at a branch site use the median of the three contacts with the three paths to it. These paths can be trivial and meet just at the median. The lifted subdivision has every branch of lower price at least \(W-nh\) and signed cost at most \(nh\), since each component used on one branch pays at most h and the marked links have negative signed cost. All six branches thus satisfy the [seven-interval obstruction](disjoint_rails_loss.md#seven-intervals) with \(B=nh\).

For completeness, a connected simple graph on \(n\ge2\) sites with no such subdivision has at most \(2n-3\) edges. Induct from two and three sites. At a cutvertex split into two sides meeting there. In the 2-connected case with a separating pair, split into two sides meeting in that pair and include the edge joining the pair on both sides. Each side is still free of the subdivision since a missing edge can be routed in the opposite side by 2-connectivity. Add the two inductive bounds and subtract at least one for the separating edge. A 3-connected graph has the subdivision by a cycle after deleting one site and a three-fan to it from that site, stopping at first arrival.

Keep at most three links per unordered pair of different components, retaining all when there are at most three. Temporarily leave out loops. The resulting graph has at most \(6n\) links and keeps L unchanged. Its parity-join parameter is at most \(6nh\), since in each component one may pair up its incidence tokens for any projected even set, joining each pair at cost at most h. Take the symmetric difference of these paths. Thus (1) of the price note holds for this list. Use that note to assign \(p_e\) realizing (2)'s \(D(A)\) on every simple projected circuit of the list. Indeed the minimum joins for these circuits give precisely the rounded values in (5) there. If there are no retained edges this step is empty.

## Restore all parallel links

Assign loops their individual values \(p_e=D(\{e\})\). In each class with omitted links fix three retained ones a,b,c. For any two of a,b,c the difference of their assigned coefficients is a multiple of P within \(2h\) of the difference of their lower prices. Compare their two-link circuits with the third by (2). For an omitted f put
\[
                p_f=p_a+D(\{b,f\})-D(\{b,a\}).
\]
Thus \(p_f-p_a\) is a multiple of P within \(2h\) of \(l_f-l_a\). For comparison with **any** retained member of the class the error is less than \(4h\).

In a simple projected circuit of size k choose retained replacements for any omitted links, preserving distinctness also in a two-link circuit. The summed coefficients change by a multiple of P differing from the change of l by less than \(4kh\). The actual D values change by a multiple of P within \(kh\) of that change of l, using (2). These multiples coincide since \(5kh<P\). This proves the assignment on every simple projected circuit.

For any nonempty even subset A of k links, decompose in Q into edge-disjoint simple circuits. We have proved
\[
            p(A)\in P\mathbb Z,\quad p(A)\ge kW,\quad
                    0<p(A)-l(A)<kh.                             \tag{3}
\]
No assumption about individual signs is necessary for this estimate. For every physical simple circuit projecting to A there are k light visits including trivial ones, so \(0<D_C-l(A)<kh\) as well. Thus
\[
                       |D_C-p(A)|<kh .                         \tag{4}
\]
If \(k\le3n\) this gives equality because both are multiples of P. It remains to rule out a failure on a very long circuit.

## Two separated shortcuts on a minimal failure

Suppose (1) fails, and take C with the fewest marked links among failures. By (4) some component X of L has at least four visits, namely the maximal light sections of C in X between marked links. Singleton sites count. The visits in X are pairwise disjoint.

Use the auxiliary graph on these visits with adjacency given by a path in X between them meeting C only at its ends. This graph is connected by splitting paths at visits. Every adjacency splits C into two smaller simple circuits, each using a nonempty proper subset of the marked links on C. The two subsets partition A. By minimality \(p(A)\) is a sum of two powers. Write it as \(D+K\) with \(D\ge K\), uniquely determined by binary expansion, including the equal case. By (3) and (4), \(D_C\) differs from this value by less than \(p(A)/24\). Thus \(D=K\) is impossible since C fails. Also \(D=2K\) is impossible since then \(D+K\) is at distance at least one third of itself from every power. Consequently \(D\ge4K\).

Place the visits in X on a circle of circumference \(D+K\), using the sums of p over successive intervening marked arcs in their order on C. Each such arc has a nonempty even projected set, since its ends are in the same component X. Its length in this description is strictly positive by (3). Thus the positions really are distinct, even though no individual sign assumption was imposed on the p's.

Every auxiliary adjacency joins positions one K-step apart, since its two split powers must be D and K. By connectedness all positions belong to a single translate of the K-grid. The auxiliary graph is a connected subgraph of a cycle with \((D+K)/K\ge5\) sites. It contains four consecutive positions, numbered \(0,1,2,3\), with the three successive adjacencies.

Take paths witnessing adjacencies 01 and 23. They are disjoint, since a common interior site would also give adjacency 02 by a path trimmed in their union. Replace both short arcs by these paths, using their actual endpoints within the visits. The two removed arcs are disjoint and each removes marked mass K. The resulting simple circuit uses fewer marked links but still has positive marked mass, now \(D-K\). This is not a power since \(D\ge4K\). It contradicts minimality, proving (1).

## Scope

This argument changes the dependence on the size of the unit graph. For a fixed number of unit components, a cap on one light turn is enough at any multiplicity. The threshold still grows with n. Equation (1) applies to individual true circuits. A closed walk with repeated sites is not asserted to have that band. See [the finite controls](check_band_prices.txt) for small projection and splitting checks.
