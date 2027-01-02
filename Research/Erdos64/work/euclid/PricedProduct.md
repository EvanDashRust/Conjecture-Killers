# The whole compatible product at the standard short radius

2 January 2027 UTC. Application of [PunctureLinkage](PunctureLinkage.md) to [Archimedes PairAllocation](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/PairAllocation.md) and [PairCongestionMoments](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/PairCongestionMoments.md). **Conditional**, including [AngularTransfer](AngularTransfer.md). The new bound prices the rectangle itself under its full avoidance condition.

## 1. Same contacts, markers and excluded chambers

Use the 2-connected minimum X of the one-defect class, with n its physical order and h the order of a minimum half-balanced cut S. Use the comparison and covering hypotheses of BoundaryBall. For any set T of at most h sites, consider an x,y path, \(x,y\in T\), in a graph consisting of whole components of \(X-T\) and any selection of the T sites restored, with their specified incidences. If a particular ordinary marker in that graph is accessible on such a passage, there is one at total price at most
\[
                           (1+h)n^{o(1)} .                       \tag{1}
\]
One can prescribe an edge instead or ask for all the fixed k changes in a bounded private marker, using the same avoiding exterior for its variants. For proper paths in a component restore just x,y with incidences into that component. This is exactly PunctureLinkage §§1,5. If the greatest size of a closed marker is \(L_k\), add \(L_k\) to the individual price bound before absorbing this fixed constant. In particular the cost in (1) does not grow with the number of **different requests**.

Apply the unrestricted construction of PairAllocation §3. Take its largest ordinary component A and \(T=N_X(A)\subseteq S\), with a list of a markers in A and b in the remaining shores off S, none of their open supports meeting S. Assume \(h\le n/8\). For some x,y in T and a fixed union W of chambers of \(X-T\) other than A, there are \(a_*,b_*\) markers on the two sides with
\[
          a_*b_*\ge\frac{4ab}{27\binom{|T|}{2}},\qquad
          \text{all }a_*b_*\text{ mixed cycles cost through }
                                      (1+h)n^{o(1)} .            \tag{2}
\]
In the version with \(\eta ab\) requests whose broad eligible pairs are confined to r pairs, the bound is \(4\eta ab/(27r)\) at one of those pairs, provided their common proper pairs are included in eligibility as verified below.

Indeed the unrestricted proof already supplies the lists and the individual passages. On the A side reprice in \(X-W\), retaining every T site. On the B side reprice in the particular chamber witnessing each marker, restoring just x,y. These are two fixed disjoint open supports even if some A choices use other T sites. Choose one priced template per marker **before** taking the product. Every A choice is compatible with every B choice and the two fixed-k variations lift independently. The total price is bounded by the sum of the two uniform allowances, still of the form (1). This does not put several A requests on the same cycle.

For the confined variant, before freezing W the chosen B chamber C has contact set \(L_C\subseteq T\). Its proper passage and the opposite proper passage in the component containing A behind \(L_C\) each satisfy (1), even retaining their original pair and markers. Their interiors remain disjoint. Thus at any radius at least the total allowance every **common proper pair** for that request is eligible. Apply the same choice of one pair per request and chamber marking of PairAllocation §§2–3 on the confined list. The \(4/27\) factor is sufficient. Reprice in the final disjoint open supports as above. It is unnecessary to preserve the price of the unrestricted reassignment itself or to assume that every cycle charge naming two members of S is a proper pair.

## 2. Price versus load

On the additional E+ input of [CeilingImplication, last section](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/CeilingImplication.md), with its fixed \(0<\delta\le1/4\), put
\[
                  \beta=(1-\delta)/(2-\delta),\qquad
                         \lambda_*=1-2\beta=\delta/(2-\delta).
\]
Use its upper separator bound for each fixed expansion exponent below \(1-\beta\). It gives \(h\le n^{\beta+o(1)}\) in the successive fixed-tolerance sense. Since
\[
            (1/2-\delta/16)-\beta
                 =\delta/(2(2-\delta))-\delta/16\ge3\delta/16,
\]
the whole product qualifies at the **standard** radius \(\lceil n^{1/2-\delta/16}\rceil\), including every prescribed variant, for all sufficiently large n. More generally any fixed exponent strictly above \(\beta\) suffices. A linear list on each side gives at one actual pair
\[
              a_*b_*\ \ge\ n^{1+\lambda_*-o(1)} .
\]
Such lists at fixed k use the separate local private extraction and may be obtained by repeated extraction with all old interiors and contacts marked. Components grouped into shores have only S as boundary. The cut and original defect cost \(o(n)\), so a sufficiently small fixed proportion can be selected at bounded support order. Use the linear shores of PairAllocation §3. The same product claim for individual ordinary sites needs no private lemma.

At this radius all original \(ab=\Omega(n^2)\) requests can be charged at common pairs. Hence the full \(\xi=1\) is available even for charges built with one proper side and avoidance of its entire chamber. At these demands, any assignment's sum of squared pair loads is at least
\[
                        (ab)^2/\binom h2
                           \ \ge\ (ab)n^{1+\lambda_*-o(1)} .
\]
This is a **lower** bound. The conditional target \(\nu<1+\lambda_*\) in Archimedes' second ledger, or \(\nu<1\) for the first, would require an incompatible **upper** bound on a positive proportion. We have not obtained it. The separate expansion inputs are not implied by having short compatible witnesses.

## 3. An extra restriction at one pair

In each of the two graphs supporting (2), a missing interval of prices at x,y with next attained price M at least \((1+h)n^\epsilon\) for a fixed positive \(\epsilon\) has gap at most \(\sqrt M\,n^{o(1)}\) by [MeshCover](MeshCover.md). On the B side one may work on any one specified chamber. The graph with x,y and all admitted B chambers also works for the union of its actual prices. There a simple x,y path uses only one chamber. These tests omit a possible direct terminal edge on the proper side. Fixing such a chamber on the B side still allows every path on the A side. Thus at any comparable scale with both maxima large relative to h, a full opposing interval through D cannot have width above \(\sqrt D\,n^{o(1)}\) if the first side attains \(4D\). Its minimum must be below D by (1). No analogous restriction for the lengths of paths through one particular marker follows without a new preserving argument.

The remaining possibilities include a huge number of markers accessible at few prices and heavy overlap among their separate passages within each side. Neither the metric nor the product argument gives new vertices to pay for replacing several such passages together.
