# Independent review of length_growth.md

I found no gap in the near-linear terminal cardinality claim in the
six-section scratch version, including the stated dependence on ε.
This is a written audit under the one-defect minimum comparisons.
No computation or formalization was used.

* In (5), with each selected inverted pair \(c,f\), the two forward
  segments arrive at \(x_c,y_f\) and continue at \(y_c,x_f\) by two
  disjoint ears. Closing the two forward strands by g and traversing
  the middle from the initial y position back to \(x_i\) gives one
  simple route. Strict comparisons separate all selected y sites,
  so in grouped mode there is at most one selected ear in each
  exterior tree. The two omitted gaps contribute \(S_c-S_f\)
  before subtracting prices. No positivity of the signed term
  in isolation is used.
* The grouped pendant-edge bound on price differences is valid,
  including repeated hosts. Nested E menus compose because the
  whole middle P segment survives contiguously and different nested
  families have disjoint y sets. This also checks the separate
  within-x choices for a single y class. In (6) the first suffix
  minimum after an unflagged i has the same y as the retained group
  representative. Equation (7) and the index-parity overlap bound
  hold even with repeated y values.
* In a with-g phase the history append B uses the left portion
  through the first failing y level. The next right portion lies
  strictly above it, so the history is usable despite the discarded
  tie class. Smaller calls restart independently. The within-phase
  nesting, halving rounded up, and possible final phase without g
  justify (10). Since \(\log_L U=O(1/e)\), the factor
  \(q^{-\rho e}\) at a new induction level absorbs U for
  \(q>L^{O(e^{-3})}\), as claimed.
* The projection at a fixed power uses just one original ear per
  exterior component. Thus simplicity and dyadic exclusion lift
  physically, and 2-degeneracy uses order below N. In Section 6
  the assignments are disjoint at P sites and each W participates
  at just one chosen node. Summing (4) is justified by
  \(\sum q_i^{1+e}\le(\sum q_i)^{1+e}\). The ε substitution and
  logarithmic optimization give the announced exponent.

The version here incorporates the improvement below and counts all nonfull components at a total additional cost z in the grouped step. This last extension is immediate because the grouped proof imposes no lower bound on the interior degrees. Neither argument prescribes a parity, interval or dyadic offset.

## An improvement to the quantitative loss

One can replace the exponent \(C/\epsilon^3\) of L in (1)
by \(C'/\epsilon^2\), retaining the same recursion.

For (4) set \(a=A/e^3\) as before to absorb U, but use
\(b(e)=B/e^2\) in the target \(L^{b(e)}q^{1+e}\). First prove
this uniformly for \(1/2<e\le1\), then for successive dyadic
ranges downwards. Within one e retain induction on q. The proof
for \(q>L^a\) is unchanged, since \(L^{b(e)}\ge4C_1UL\)
uniformly for B sufficiently large. For \(q\le L^a\) in the
first range use \(2q^2\), at a bounded power cost of L. For
\(e\le1/2\) use the result already established at 2e:
\[
 |D|\le L^{b(2e)}q^{1+2e}
       \le L^{b(2e)+ae}q^{1+e}\le L^{b(e)}q^{1+e}.
\]
The last inequality holds for \(3B/4\ge A\). This closes the
two inductions. All final substitutions use only constant factors
in the exponent of L. Taking \(\epsilon=(\log L/L)^{1/3}\)
therefore gives
\[
      k\ge m\exp[-O((\log m)^{2/3}
                       (\log\log(4m))^{1/3})]
\]
for bounded z.
