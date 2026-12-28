# A bounded quotient path suffices for consistent prices

Use [the band notation](band_prices.md) and the single-turn parameter h of [repeated visits](repeated_visits.md). In particular \(Q\) is the multigraph on the unit components. Suppose each simple path of its underlying simple graph has at most b **vertices**, \(b\ge1\). There is a finite \(C_b\), independent of the number of links and the number of components, for which
\[
 W\ge C_b h\quad\Longrightarrow\quad
       D_C=\sum_{e\in E(C)\cap F}p_e
\]
simultaneously on all simple circuits C meeting F, for one assignment of real coefficients \(p_e\). A sufficient choice is
\[
          C_b=24+4b(2b+1)+3\sum_{i=0}^{b-1}6^i .
\]
Take \(h>0\), since otherwise no circuit uses a link. Every simple circuit of Q has at most b edges, and its lifts all use the same dyadic band by (2) of [repeated visits](repeated_visits.md), using b in place of n in that local calculation. Denote its lower power by D.

## Assign on simple quotient circuits

Any chosen set of at most \(b(2b+1)\) links admits a common assignment on its simple projected circuits. Delete the other links and keep all of L. A parity join for an even subset of the chosen links can be obtained by pairing its incidences in each component, at total cost at most \(b(2b+1)h\). Use [band prices](band_prices.md) on each connected part with links. Every simple projected circuit there has the same turn options as before, and its rounded value is its D. Here we need no degree condition in this algebraic application.

Ignore quotient bridges, assigning them zero, and partition the remaining edges by equality of their nonempty families of simple circuits in Q. For each class X and \(e\in X\) there are two simple circuits \(A_X,B_X\) containing e, possibly identical, whose common edges are exactly X.

For a loop take the loop twice. Otherwise in \(Q-e\) all other edges of X are precisely the bridges separating the ends of e. An edge on every path between them forms a two-edge cut with e and conversely by circuit parity. In the components left after deleting bridges, use two edge-disjoint simple paths between successive required sites by the edge version of Menger's theorem, allowing two trivial paths at the same site. Concatenate with the required bridges and close each with e.

Fix a decomposition of \(A_X\triangle B_X\) into simple circuits \(D_i'\) of Q, and define
\[
                    2p_X=D(A_X)+D(B_X)-\sum_i D(D_i').
\]
Every assignment realizing these circuit values must sum to \(p_X\) on X. Give one edge of X the value \(p_X\), the others zero. To verify a simple circuit A, take its edges and the two chosen witnesses for each class occurring on A. There are at most \(b+2b^2\) edges. The local assignment above realizes their values, so it has the prescribed sum on each of these classes. A is a union of entire classes, giving the assertion for A. This is why unbounded edge multiplicity or arbitrarily many branches at a site cause no ambiguity.

## Return from the projection

For every physical simple circuit C using k links with set A, formulas (3) and (4) of [repeated visits](repeated_visits.md) now apply. In particular
\[
      p(A)\in P\mathbb Z,\qquad p(A)\ge kW,\qquad
                           |D_C-p(A)|<kh.
\]
Here P is the least power at least \(W+2\). If there is a counterexample, take one with the fewest links. Then each unit component has at most three visits. Indeed the [two-shortcut argument](repeated_visits.md#two-separated-shortcuts-on-a-minimal-failure) only needs the preceding estimates, the positivity in (3) on every nonempty even subset, and minimality. The use of n there to find a component with four visits is unnecessary if one is already present.

Consequently the projection of the counterexample is connected on its support, with maximum degree at most six counting a loop twice. From one vertex all its sites are reached in at most \(b-1\) steps. Thus there are at most \(\sum_{i=0}^{b-1}6^i\) sites and \(k\le3\sum_{i=0}^{b-1}6^i\). This gives \(|D_C-p(A)|<P\), impossible for unequal multiples. So the assignment is valid on all the required circuits.

This result sets prices only after a bound on the lengths of simple quotient paths. [Weighted shallow deletion](shallow_deletion.md) will be used to arrange such a bound on most edges. Its deleted incidences must then be accounted for separately.
