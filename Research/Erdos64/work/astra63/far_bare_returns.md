# A polynomial span of bare returns is necessary at power-small width

30 December 2026 UTC. Synthesis of [three-contact descent](three_contact_descent.md), [the cut on nonbare returns](narrow_return_cut.md) and [the unbounded modulus test](unbounded_window_moduli.md). The conclusion concerns arbitrarily narrow families under a fixed power loss, if they exist. It includes full logical degrees without a bound.

## 1. Result and placement

Start with any sequence of ordinary chains of maximum \(P\to\infty\) strictly below the one-defect minimum N. Suppose the largest interval of consecutive prices has width at most \(P^{1-\epsilon}\), for fixed \(\epsilon>0\).

Apply the initial longest-path restriction and the selection in [three-contact descent §§1–4](three_contact_descent.md#1-the-terminal-comparison-used-here). In its chosen physical graph we obtain a rigid opening G of a body B with true maximum b, and a logical path A with a section X having m bare steps. In particular
\[
                m\ge P^{c_\epsilon},\qquad |E(X)|\sim m
\]
for some fixed \(c_\epsilon>0\). All powers in this note are asymptotic bounds. The tests on physical prices always use the full slots at the indicated occurrences.

* At a **nonzero stop**, use its region U and fixed terminal pair. A is a maximizing proper passage through U at true maxima, X is its whole length. The other exterior contacts cannot be used internally, and the exterior reserved step of one is guaranteed by §4 there.
* At **level zero**, use the original marker ends and take a terminal route with a nonbare slot f reserved and a disjoint section containing \(b^{1-o(1)}\) bare steps as in [the reserved route argument](rigid_width_rank.md#1-choice-of-route). Among terminal routes containing that f, maximize total score, using \(p_e\) off Z and one on Z as in [the narrow cut](narrow_return_cut.md). Use this route as A, taking X to be a section with the most bare steps after breaking it at f and the at most two slots Z.

In the latter case the bounded special steps and the remaining nonbare bill \(O(b^{1-\kappa})\) cannot account for the score, so \(m=b^{1-o(1)}\). In both cases the bounds of §4 there apply. In particular
\[
                b^{1-\kappa}+w+D_{i+1}=O(m^{1-\eta/2})
\]
with i the stopping level and w the terminal width in B. A portion of X consisting of bare steps cannot be replaced off A by a strictly longer bare path in the chosen domain. In the level-zero case this preserves f. In the nonzero case the domain consists of U with the two selected contacts, using the original edges into them.

A proper return has distinct tips on A and is otherwise off A with no A edge. At a nonzero stop it is confined to U and has its tips away from the two terminals.

**Claim.** For every \(0<\rho<1\) there exists \(\alpha>0\) such that even after any further deletion of \(O(m^{1-\rho})\) sites there are at least \(m^{1-\rho}\) pairwise vertex-disjoint proper returns, each with a tip in X, each spanning at least \(m^\alpha\) logical steps on A and **every one of their slots bare**. All the returns can be required to avoid a common set of \(O(m^{1-\tau})\) sites, for some \(\tau>0\), after whose removal **every** surviving proper A-return in the domain is bare. No assertion of simultaneous use of these returns on one path is made.

## 2. Passing the nonbare cut to A

We verify the application of [the cut proof](narrow_return_cut.md). Work in the domain just specified, using one artificial link between the ends of A to read the order cyclically. At level zero this is the marker, and f is separately protected. Delete the ends of f and Z in the matching test only, when present. This costs a bounded number. At a nonzero stop add the boundary contacts to the cut when needed, never to a comparison as internal sites of a proper return. The total score on A is \(O(m^{1+o(1)})\) at level zero and asymptotic to m at nonzero level.

Here is a local length check at a nonzero stop. Every simple logical path in U has \(O(p(U))=O(m)\) steps, where \(p(U)\) is the largest true maximum on any proper pair in U. The selected pair has maximum at least \(p(U)/2\) by taking the robust edge at the **actual** maximum in [the selection proof](three_contact_descent.md#4-selecting-a-place-where-all-large-restorations-cost-only-a-bounded-count). Every cycle in U has at most \(2p(U)\) edges, by two disjoint approaches to two different exterior contacts in the original 3-connected host. A cycle can also be tested in the following completions.

* When U is 2-connected use the simple 3-connected graph obtained by adding one vertex joined to all different boundary attachment sites as in [the routing lemma](three_contact_marks.md#3-no-internal-cutvertex). A cycle through that vertex gives a passage between exterior contacts. If both contacts coincide, approach the open part from a different contact using connectivity in U, up to first hit. The two tails tested separately bound the passage by \(2p(U)\).
* With a cutvertex there are at most two nonbridge blocks and one intervening edge, as in [the cut case](three_contact_marks.md#4-with-internal-cutvertices). On a nonbridge end block use its three-neighbor completion from that proof. A cycle through the extra vertex opens between the two local contacts or between one of them and the joint. In the latter case continue past the joint to the opposite single contact. These are genuine proper passages. Bridges at the ends add at most two more edges.

[The ten-cycle cover](path_price_cut.md#other-paths) in these completions gives the claimed length bound, including a path confined to one block. The true nonbare bill on those paths is already \(o(m)\). Thus all simple paths in the domain have total score \(O(m)\). At level zero use \(O(b)\) by the original ten-cycle calculation.

Use b at level zero and m at a nonzero stop as the scale in the cut proof. In both cases the simultaneous nonbare cost outside Z and terminal width have a fixed power saving on that scale. At level zero a matching of size \(m^{1-o(1)}\) is still of size \(b^{1-o(1)}\). We check the other dependencies.

1. In §2 there the arc is A itself, without the two approaches. All bin choices extend on the fixed terminal route. Split at the protected edges, so variations on disjoint sections still concatenate. The two-bin tests use just the simple-path bound above. The artificial link is outside every physical test.
2. In §3 a designated return inside one bin costs at most the price of its span by the maximizing choice of A. The two- and four-ear comparisons drop only gaps within individual small bins. Their rethreadings therefore preserve the artificial link and f when present. Opening again gives a competitor in the original maximization. Later enlarged choices stay at the same tips, so no new approaches are needed.
3. In §4 the ordered-link argument requires only a bound on the total score of a simple circuit. This holds also for a circuit using the artificial link, by removing it to give one simple path. That argument need not preserve f. Same-rail and hull-order comparisons drop only gaps inside the small bins, so still preserve every protected edge. Include the old contacts at a nonzero stop in S by a bounded enlargement. Thus every interior E used for the three-fan or the fold has all original incidences going only to the indicated places. The three-fan itself is in the original 3-connected graph. If a component is assumed to have no S neighbor, it cannot use any missing incidence to leave before hitting A.
4. In §§5–7 all openings are actual physical paths or cycles, and the power count remains \(O(\log b)=O(\log m)\). The unit pair in a menu within A still changes a real B price regardless of the fixed exterior prices, which need not be small.

Consequently the [nonbare return cut](narrow_return_cut.md#7-the-cut) of size \(O(m^{1-\tau})\) follows for a fixed positive \(\tau\), also covering every nonbare A step by its ends.

## 3. Forcing the span

Fix \(0<\sigma<\min(\rho,\tau)\). Suppose the asserted family cannot be taken even at some threshold \(d=m^{o(1)}\). Count all sites deleted in §2 and by the additional deletion as part of an initial \(O(m^{1-\sigma})\) set. Thus even \(m^{1-\sigma}\) disjoint returns of span d with one tip in X do not exist in the specified domain after that loss.

At level zero apply [the subpower window test](subpower_windows.md) and [the high-modulus calculation](unbounded_window_moduli.md) in G with that count exponent. The maximizing rule used for bare windows is precisely the comparison of §1. In the proof that uses the earlier [width windows](width_exact_windows.md), maximality in bare count is needed only to exclude a longer bare passage on an entirely bare interval. The unchanged parts between the modified windows retain f and all other protected edges. The other required data are just the actual nonbare bill, terminal width, number of labels, original 3-connectivity and degree comparisons. At a nonzero level apply [the inheritance argument](window_inheritance.md) inside U, using the two exterior costs differing by one. Its lower bound on the maximum holds with a fixed exponent loss strictly below \(\kappa\), since \(i\eta<\kappa/2\).

In both cases the outcome would be \(\Omega_\lambda(m)\) disjoint nonadjacent interiors V attached at distinct bare bivalents and with the two other exits in a set of \(h=O(m^{1-\sigma'})\) labels for some \(\sigma'>0\). Their individual folds succeed with actual incidences. In the nonzero case discard any with exterior contacts outside U. There are at most four, by the number of outgoing incidences from U. Similarly an interior containing a neighbor on U of a boundary edge costs at most one per such site. At each base the two other bare through incidences are still present.

Choose the sufficiently small fixed \(\lambda\) in that result below \(\eta/4\). The price on each such V is at least \(m^{1-\lambda}>D_{i+1}\). This contradicts the \(O(h+1)\) bound in [the stopping argument](three_contact_descent.md#5-application-to-sparse-label-restorations). This particular use of the stopping threshold counts each restoration once, even in a list involving different real label choices.

Finally, failure of every fixed positive span exponent would give such failures with \(d=\lceil m^{1/j}\rceil\) at successively larger j and m. One can absorb the deletion constants using the strict slack in \(\sigma<\rho\). This diagonal contradiction proves the claim. The count and span exponents are not independent. In particular no assertion that \(\alpha>\rho\) has been proved.

## Scope

The graph selected at the beginning may have lost edges and whole regions of the initial chain. Its choices are still real in the initial graph, but a degree assertion in the initially given embedding need not follow. This is a necessary structure inside some genuine narrow example if such examples exist. It concerns a matching, not the order of its tips, and does not show that the large bare returns can all be varied simultaneously. Neither a uniform linear interval nor an unrestricted ceiling follows from this proof.

The dependencies above are written results with finite controls at earlier steps. The new geometric [tests](check_three_contact_marks.py) include two obstructions if the entry hypotheses are lost, and [the cut tests](check_narrow_return_cut.py) distinguish simultaneous choices from addition of numerical price sets. There is no formal verification of this full implication here.
