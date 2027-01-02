# Adjustable prices across a cut of the true exterior labels

2 January 2027 UTC. We extend [activation at a prescribed scale](activation_band.md) to a cut of the outside names. The extra charge is for a transversal of the actual short approaches to the boundary. One may use a vertex cover of the **actual crossing edges** between the open region and its complement. It can be much smaller than either side's number of incident vertices. The two endpoints of the new path can move. Its adjustments all use the same physical pair.

## 1. Statement

Use the ambient 2-connected simple dyadic-free X of order \(n\le2N\), numerical comparison below N, and the fixed local, rank and bisection inputs of [the activation theorem](activation_band.md#1-result-and-dependencies). Let U be a nonempty connected induced open set, \(Y=N_X(U)\setminus U\), and split Y into two nonempty classes \(Y_0,Y_1\). All labels of each one class must lie in a common component of \(X-U\). The components for the two classes may coincide or be distinct. A transverse path goes from \(Y_0\) to \(Y_1\), with a nonempty open part entirely in U. No direct edge between labels is eligible.

Let \(\nu\) be the maximum size of a matching of actual edges from U to Y. Suppose there is a transverse path P of price m, where
\[
          m\to\infty,\qquad 1+z+\tau_s(X)+\nu=o(m),\qquad
                    s\ln(2n)+T=m^{o(1)}.                    \tag{1}
\]
Here z counts the original X sites of degree below three, s is the short cycle length bound, and T is the X bisection error of [the screening test](activation_screen.md#1-hypotheses-throughout-the-argument). At subpower z and polynomial m these two estimates and \(\tau_s=0\) are available on [the stated inputs](activation_band.md#1-result-and-dependencies).

For any fixed \(k\ge1\) and \(0<\eta<1/4\) there is a transverse path, with k independent unit changes in one bounded private network, all of its prices in
\[
                        [m-\eta m,m+\eta m].                    \tag{2}
\]
No restriction on the order or diameter of a component in \(X-U\) is needed. When \(\nu=o(m)\), the number of labels and the number of sites of U losing edges on deletion of Y can both exceed m.

More generally one can **drop the matching condition** in (1) and replace it by the following. Take \(r=\lceil C_k s\ln(2n)\rceil\) as in §2. Consider all approaches starting at an internal P site and ending in Y at cost at most r, open in U off P. Let \(\kappa\) be the minimum cardinality of a vertex set meeting these paths, with hits at either end allowed. Then
\[
                      \kappa\le c_{k,\eta}m
\]
suffices for a small fixed positive coefficient. Indeed \(\kappa\le2\nu\) by taking all endpoints of a maximum crossing matching, which meets every crossing edge by maximality. A failure of (2) would therefore give a linear transversal of genuine r-short approaches and at least \(c_{k,\eta}m/(r+1)\) vertex-disjoint such approaches by greedily selecting paths. By the vertex form of Menger's theorem applied in U with all label incidences, it would also give more than \(c_{k,\eta}m\) disjoint approaches if the cost bound is dropped. Trim at the last internal P site before first reaching Y.

For the proof use two formal endpoint names 0 and m for the two classes. Retain every eligible edge in U and every actual incidence to Y, recording its actual label even when two such edges now have equal formal ends. Each simple 0-to-m path on these names with a nonempty interior lifts to a true transverse path. Only **one** incidence at each name is used and the two labels are different. Each selected private network is physical, with its open sites in U and all choices preserving its actual contacts. In particular the lift of (2) keeps both actual end labels fixed as those choices vary. All applications of order comparison, degree, growth and the ambient metric below are in the original X or its genuine subgraphs.

## 2. Restricting how many outside vertices need to be marked

Assume toward contradiction that (2) fails. In particular P itself cannot visit an open site of a bounded adjustable network with open sites in U, since all options there would change price by a bounded amount. Use
\[
      r=\lceil C_k s\ln(2n)\rceil\ge2,\qquad R=4r^2
\]
with \(C_k\) sufficiently large for [the localized wave](shared_anchor_local.md#2-the-localized-wave), including whole support sizes. In the position graph J on P keep consecutive positions and all ordinary links through R, allowing each true label incidence to its corresponding endpoint name. Open sites of links must be in U off P. Given \(Z\subset U-V(P)\) with \(R|Z|=o(m)\), require these open sites to miss Z. Mark M consisting of both ends and the tips of all active links through R whose whole open supports avoid Z, with k choices and the same bounded network convention as in the activation proof.

For \(I\subset V(P)-M\) we claim
\[
              |I|\ll_{k,\eta}
           1+z+\tau_s(X)+\kappa+R|Z|+|\partial_J I|.              \tag{3}
\]
In particular there is no r or R multiplying \(\kappa\).

Split a minimum transversal of the stated approaches into \(B\subset U,\ C\subset Y\), with \(|B|+|C|=\kappa\). Initially block \(I\cap B\) from starting. For each \(q\in B-(V(P)\cup Z)\) take the eligible approaches from I to q of price at most r lying in U, missing Z, and meeting P only at their start. If none exist do nothing. Otherwise [the common-site and two-fan lemma](shared_anchor_portal.md#2-one-replacement-for-each-site-of-a-proposed-cut) gives one site \(c_q\) on **every** such approach. In its first case \(c_q\) is the only possible start, so block it too. In its other case \(c_q\in U-(V(P)\cup Z)\) has a fan to two distinct I sites, of summed cost at most \(r(r+1)\), with the same avoidance of Z and no other P visits. Put these latter \(c_q\) into Q. At this stage at most \(2\kappa\) starts were blocked and \(|Q|\le\kappa\).

Two implications hold throughout.

1. An approach from a remaining start within r edges, open off \(P,Y,Z,Q\), cannot pass through a site of B before stopping. At a P site of B it would have to stop already. At a site in Z or Q it stops too. For every other such site the prefix ending there would force a blocked start or a hit at \(c_q\). In particular if the first stop is a true label it belongs to C. An approach to a label outside C would miss the whole transversal.
2. There cannot be an active arm of price and support through r, open off \(P,Y,Z,Q\), from a remaining start to Q, with its network also missing Z. Indeed use the two-fan transfer at its endpoint in Q. This supplies a true simple active P ear between two different I sites, with its whole open support in U missing Z and costing at most \(r(r+1)+2r\le R\) in price and support order. The construction works by retaining one edge in the open network on the arm or on the path between the fan tips. Inserting an excursion between successive hits or taking the initial prefix and a fan continuation retains this edge on a simple P ear. The two true contacts then force the full traversal. This contradicts avoidance of M by I. The fan may meet the other sites of Q and later blocked sites. It is only the initial Z that matters to M.

## 3. The wave with the original stars

Run the [sparse-loss procedure](activation_parity.md#2-a-sparse-loss-off-the-path) with the following precise terminal convention. Initially make each site of Z a separate group, and write \(Z'\) for the union of the current groups. Keep Q separate. At a step take \(I'\) to be the remaining starts in I after the initial blocks and one block per earlier step. Stop arms at P, **any** label in Y, Q or \(Z'\). The growth test is on real X edges and uses its actual vertices. The threshold for an active arm through r is
\[
             |I'|>A_k\big(1+z+\tau_s+\kappa+
                  |\partial_J I|+|I-I'|+|Z'|\big).               \tag{4}
\]
Here and in the argument, an active arm keeps its network open off the terminals, and each arm reaches a terminal different from its start.

To verify (4), start with the actual P edges incident to \(I'\). Their component count is at most \(1+|\partial_J I|+|I-I'|\), by the consecutive runs. Use the original short mixed turns at ordinary missing stars other than terminals excluded from growth. The [first-hit extension](shared_anchor_wave.md#2-a-short-witness-with-one-unblocked-tip) still supplies an eligible witness starting in \(I'\) for each added edge. It follows the new portion to the next terminal or the first further hit on the old witness, retaining the appropriate old prefix or replacing an old portion. In particular it stops **before** taking any step outside U after a first label. The witnesses cost at most r, by choosing the same growth length and allowing the last bounded private change.

By implication 1 of §2, every actual label reached by a witness is in C. Even allowing the two initial labels, at most \(\kappa+2\) label vertices occur in the test. The ordinary P sites reached outside \(I'\) are in \(\partial_J I\) or \(I-I'\), by the witnesses avoiding Z. All remaining blocked sites number at most \(|Q|+|Z'|\). At the local extraction mark all these sites, all missing stars and the original low sites. The open set given by [the private input](finite_private.md#1-local-lemma) then lies in U with its true stars. If it meets P internally we have the immediate option already excluded. Otherwise use its witnessing arm and the same bounded changes. If this extraction fails, the short mixed turns give multiplicative growth of the number of actual edges for \(O_k(\ln(2n))\) rounds exactly as in [the local wave](shared_anchor_local.md#2-the-localized-wave). The error counts in that argument are bounded by the bracket in (4), so the same contradiction proves (4).

A P or Y arrival supplies an active edge in the definition of M. A Q arrival contradicts implication 2. Thus every active arrival is in \(Z'\). Adjoin the whole new open support to its arrival group and block the new start. At most \(O_\eta(1+|Z|)\) steps are considered. Their total support order is \(O_\eta(r(1+|Z|))=o(m)\). Two starts at distance at most \(\eta m\) assigned to the same group give (2) by taking the later arm and continuing in the old group back to the first start, using the new k changes. This genuine ear between internal positions misses P and Y on its open part. Thus a group receives at most \(1+1/\eta\) starts. Failure of (3) at a sufficiently large coefficient would allow more steps than this by (4), proving (3).

## 4. Screening and the actual lift

Apply [the bin and reserve proof](activation_bins.md) and [the activation proof](activation_band.md) to the two formal names with the bound R just chosen. We detail the checks where an identification could affect them.

* The [screening proof](activation_screen.md#2-keep-the-original-matchings) takes maximal families with disjoint tips in the **formal** path. Disjoint open supports lie entirely inside U. The reversal and same-rail switches, off-P connector test and third-link rows are assertions about a single simple path with the same endpoint names. Each resulting path uses exactly one incidence to each endpoint name. It therefore lifts with the k variations at the retained active ear. None of these tests needs a cycle comparison after identifying labels. Two ordinary approaches ending at one formal name are never concatenated through that name as an internal link.
* In [the projection argument](activation_screen.md#3-project-onto-two-physical-paths), the central matched ranks and their two joining rungs avoid both formal ends. Indeed the formal ends, if on a matched rail, have extreme ranks. For a short path in X from a central rail, stop on first arrival at **any** exterior vertex. The last part from a P site gives a link to its formal end, or one consecutive step. It leaves the rails or displaces rank too far, exactly the prohibited first exit or movement. The rank estimate for successive projections thus still holds, before any identification.
* If the putative outer-to-inner link E lands at a formal end using a different actual label, connect that label to the corresponding old endpoint within its component of \(X-U\). This gives the required second route for ambient bisection, after loop erasure. A projection onto the added exterior path already reaches the exterior. One onto the genuine E can be extended to its nearer end at cost at most \(D/2\), as can one on a rung. If that end is a label, the same first-exit contradiction applies. Neither exterior diameter nor exterior toll occurs in this test. The shortest eligible interval I in the screening proof can contain a formal endpoint only in the default choice of the entire path.
* Equation (3) supplies the required paths in J for the weighted collar proof by the same minimum-cut test, since the extra charge can be made sufficiently small compared to m. Explicitly, with coefficient A in (3) and \(\rho=\eta/1000\), take \(c_{k,\eta}\le\rho/(100(1+A))\). A cut of this size against \(\rho m/2\) starts leaves a union of components of order at least \(\rho m/2-c_{k,\eta}m\) with J boundary at most \(c_{k,\eta}m\), violating (3). Robustness uses only blocking off P inside U. For a link landing at one formal end count the open support but no exterior sites. Ordinary links include edges of price one, even with equal formal incidences. The fine-bin and pointer counts are counts of **formal positions**. At a repeated exit h to an endpoint it is enough that all actual labels have its color.
* In the lift, all selected links are private off P and off the two formal endpoints, with their interiors in U. The endpoint assignment has degree one at each extreme name. When a selected arrival lands at a formal endpoint use its actual incidence as the terminal edge. When it lands inside the end neighborhood use the appropriate old prefix or suffix, with the initial label. In particular an end neighborhood containing a whole merged group of roots never needs two different labels at one extreme.
* In [the reserve switch](activation_band.md#2-a-departure-with-a-reserve), even when both primary and backup aim at the same formal end they need not reach the same actual label. Apply the switch on formal positions. If the terminal edge is changed, take its new label in that same color. No path needs to walk from one label to the other. As before, the final path is a single simple path with degree one at each formal end. In particular every combination of the retained adjustments lifts to a true transverse path with a nonempty open part.

These checks prove (2).

## 5. Connected choices on the label set

Assume all Y belong to one exterior component and take the [proper price mesh](metric_jump_cut.md#5-the-price-graph-of-all-labels) on its stated inputs. Write M for the maximum price through U, without fixing either endpoint. For any polynomial scale \(m\ge n^a\), \(a>0\) fixed, with
\[
               m\le M/2,\qquad z=n^{o(1)}\text{ or bounded},
                  \qquad \nu=o(m),
\]
make a graph on Y using an edge only when that actual pair has a transverse passage with k independent unit changes all in \([(1-\eta)m,m]\). This graph is **connected**. In the edge criterion transverse just means between the two indicated different labels.

Indeed any nonempty cut of Y has a transverse maximum at least \(M/2\) by approaching a longest passage from the opposite side if necessary. At the target \((1-\eta/3)m\), the mesh with tolerance \(\eta/4\) supplies a transverse price p between \((1-\eta/4)(1-\eta/3)m\) and the target, for sufficiently large n. Apply (2) at p with tolerance \(\eta/4\). Both rounded extremes are safely inside the required band. The constants are uniform in the cut, since a failing choice of cut in each graph would give a sequence violating the proof. Thus the graph crosses every cut. The same argument applies to any one cut whose transverse maximum is at least m.

The graph records alternatives. It does not give simultaneous private traversals of a spanning tree inside U. [The independent-region application](shared_anchor_regions.md) uses just one crossing from each open region. [Finite controls](shared_anchor_palette_check.py) and [receipt](shared_anchor_palette_check.txt) test the cover, replacement and variable endpoint conventions.
