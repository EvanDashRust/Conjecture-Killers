# The lowest fixed-width price after a short-generator allowance

2 January 2027 UTC. This uses the order v of the **individual** receiver and its own cycle-space threshold. There is no term charged at the order N of an unknown minimum. Unlike [the order-free renewal proof](bank_all_prices.md), the result is useful when a local length scale is small. It gives an explicit superpolynomial lower requirement on v for some unresolved failures.

## 1. Any shortest passage can seed the wave

Take a genuine simple two-connected dyadic-free body X of order v strictly below N, with its two bivalent terminals and all other stars full. Write d and p for minimum and maximum simple through lengths. Let s be any length threshold generating the binary cycle space by simple cycles. Fix an integer \(W\ge1\). On the [finite private lemma](finite_private.md#1-local-lemma), for sufficiently large p, all W increments of an actual integer interval can be obtained with common first and last edges and upper price at most
\[
                         d+C_W s\log(2v/(d+1)).                  \tag{1}
\]
This needs no exterior. The chosen common first and last edges need not be those of a given minimizer.

Start with a shortest terminal path. Every reached edge has an actual terminal witness, initially at price d. At each reached site, including a terminal, with a missing incidence take a mixed turn with one seen and one missing edge on a simple short generator. Such a turn exists by the parity of the seen incident edges, since deleting the site leaves X connected. Add the whole generator, using the previous round to find the witnesses. For a new edge the generator has at least two hits on a previous witness through its seen edge. Its piece containing the new edge between consecutive such hits replaces the old witness section, so the witness upper price increases by at most s. This is the [mixed-turn proof](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece), here seeded at d.

Mark the two terminals and all sites missing an incidence. Above a fixed size threshold, failure of the private lemma's size inequality means that a fixed positive fraction of sites are nonterminals with missing incidences. Each adds one edge counted at most twice. By strict comparison every subgraph of X has fewer than twice its order in edges, so the edge count increases by a fixed factor depending only on W. Below the fixed threshold there can be just a bounded number of rounds as long as a new edge appears. If no edge is added, the reached graph is X by connectivity. This is why turns at the original terminals were permitted during the growth. Thus the private size inequality holds within \(O_W(\log(2v/(d+1)))\) rounds at large p. Take a current witness visiting an open site of the bounded private piece. Its two original ends were marked, so it traverses the piece fully between its two contacts. Use the W unit changes there at bounded extra cost. All their variable bodies are internal to the open piece, so the first and last edges of this final family can stay fixed, proving (1).

For a genuine serial slot let v be its own order and take s bounding the short-generation thresholds on all its nonbridge terms. The same estimate holds with \(\log(2v)\) in place of the logarithm in (1). Use (1) in one term above its fixed cutoff, fixing the other terms at their minima. If all terms have bounded maximum, at least \(W+2\) terms occur for large p since actual joins cost at most one plus the number of raw terms. Use W ordinary unit changes among the internal terms at bounded extra cost.

## 2. Local price consequences

On the additional quantitative inputs of [forward spacing](expander_forward_spacing.md#5-a-quantitative-consequence) and [the short-span bound](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start), one may take the additive error in either result through
\[
                        C_W\exp(C_W\log^{3/4}(2v)).
\]
Each invocation here uses an actual two-connected term with only its two low sites. Use [the global-log rank inequality](restart_rate.md#6-the-single-test-scale) with the improved threshold, so both terms tend to zero at \(s=\exp(C\ln^{3/4}(3v))\) for sufficiently large fixed C. The local estimate with additive z alone would not give rank zero. Consequently for
\[
                       \log(2v)=o\big(\log^{4/3}(2p)\big)
\]
the interval lies in \([d,d+p^{o(1)}]\), including for superpolynomial v in p. To miss the fixed width through \(d+p^\alpha\) at fixed \(\alpha>0\) therefore requires \(\log(2v)\gtrsim_{\alpha,W}\log^{4/3}(2p)\). The finite version (1) keeps an individual small s even then. This does not bound s by a subpower of p in general.

A separate unshifted conclusion applies in a true close pair of disjoint slots with an exterior connector of price c and common hub, as in [the renewal calculation](bank_all_prices.md#6-a-fresh-bank-for-all-diverging-maxima). Write \(v_i,d_i\) for each slot order and minimum. By [connected signed distance](path_signed_scale.md#1-statement) on the same quantitative inputs,
\[
        d_1+d_2\ll c+\sum_{i=1}^2\exp(C\log^{3/4}(2v_i)).
\]
Indeed their two individually supplied intervals plus c all close to actual cycles. Their combined upper minus twice lower endpoint is strictly negative. Substitute the two lower estimates on the individual excesses to prove the claim. Thus when c is subpower in a working price p and both local volumes satisfy the displayed logarithmic condition at p, each diverging slot supplies the requested bank already through \(p^{o(1)}\). One may also use c through a sufficiently small absolute multiple of \(d_1+d_2\) by absorption. A general connector merely through a large multiple of the minima does not justify this last step.

The [wave checks](radial_path_volume_check.py) and [receipt](radial_path_volume_check.txt) include the single-cycle splice with the two original terminals among the allowed hits.
