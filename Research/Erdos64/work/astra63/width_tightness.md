# Tightness of interval widths without a bound on the other prices

The only price inputs in this theorem are the independent interval tests. The logical degree hypothesis in this proof is [uniform integrability](activation_groups.md). The argument also applies with a fixed degree bound. It does not use order minimality.

Take finite simple graphs on \(n_i\to\infty\) sites with \(o(n_i)\) marks. Every nonempty set avoiding the marks with at least three sites in its complement has at least three outside neighbors. The degrees are uniformly integrable on the \(n_i\) scale. Each edge is a unit edge of price one or has a chosen interval \([l_e,u_e]\) of positive integer prices with \(u_e\ge2l_e+1\). On every simple circuit require the full independent sum to miss the dyadics \(4,8,16,\ldots\). Put \(w_e=u_e-l_e\), zero on unit edges.

**Theorem.**
\[
              \lim_{J\to\infty}\limsup_i
                 \frac{\#\{e:w_e>J\}}{n_i}=0 .                  \tag{1}
\]
A physical slot may have prices very far beyond its chosen interval. We never have to bound them. One may choose a widest qualifying interval at each slot before applying (1).

## Two different cutoffs

Suppose (1) fails. By passing to a subsequence, there are sets F of at least \(\alpha n\) edges for fixed \(\alpha>0\), of minimum width \(W\to\infty\), with all other widths tight by count. Here n is the order at the current index. First require a fixed positive fraction above a diverging cutoff and pass to limiting counts per n at every fixed integer width. The sum of the limiting counts is finite by the degree assumption. Take a slowly diverging cutoff below the first one so that the sum of the errors in the normalized counts through it tends to zero. Use all edges above this slower cutoff for F. This gives the asserted tightness on the rest.

Remove nonselected edges of width above \(\sqrt W\), costing \(o(n)\) by tightness, and mark their ends. Keep every logical site. Pad to at least three marks. For the other nonselected edges keep the **whole chosen interval**. Its prices are at most \(J=2\sqrt W\) since \(l_e\le w_e\) on such a nonbare edge. For any application considering only one price on each of these edges take the lower one. We have \(W/J\to\infty\).

## Localize in the logical graph

Fix \(\rho=\alpha/10^5\) and the integer T of [the level estimate](weighted_turn_charge.md#distance-to-the-marked-links-suffices-instead-of-short-circuits) for this tolerance. Choose \(\eta=\rho/T\).

Use [the active-edge argument through the shallow deletion step](activation_density.md#cut-the-active-part-at-small-cost), with this \(\eta\). For clarity, it needs only the logical degree hypothesis, the padded three-neighbor condition and the independent price choices fixed above. The edges \(U_s\) are F and all edges on short logical circuits through F. By [the incidence group proof](activation_groups.md) and convergence of the nested active counts, some fixed s leaves at most \(\eta n\) sites incident to both active and inactive edges. Discard at most \(\eta n\) active edges to bound the degrees on every retained witness. The [minor bound](activation_minor.md) then holds uniformly through any prescribed fixed depth eventually. The [weighted deletion theorem](shallow_deletion.md) costs at most another \(\eta n\) edges for a fixed upper bound b on the order of every surviving simple path.

Keep the surviving active graph, omitting isolated vertices. Retain all initial marks that remain, mark the mixed sites, and mark both ends of the discarded active edges when present. Thus there are at most \(5\eta n+o(n)\) marks. Every unmarked site kept has all its incidences in the original graph. Since the three padded marks remain outside any tested unmarked set **in the original graph**, the stronger neighbor test with no complement exception holds on this graph.

## Apply the two-cost comparison

Use the remaining edges of F as links. Each other edge e has costs \(d_e,b_e\) given by its lower and upper choices. A simple path in the quotient by the light components has at most b vertices. Indeed it lifts to a simple path by connecting the incidences independently at every visited component. Each single light turn costs at most bJ at the lower prices. Consequently [the bounded quotient theorem](short_quotient.md) applies at those lower prices by subdividing the light edges as in [the weighted comparison](weighted_turn_charge.md#how-to-obtain-the-prices). Those subdivisions do not enter the degree or vertex counts.

This gives additive powers on every simple circuit using links, persisting when the light prices increase to their chosen upper ends. Apply (8) of the weighted comparison. The number of surviving links satisfies
\[
    (\alpha-2\eta)n\le2012\big(T(5\eta n+o(n))+\rho n\big).
\]
Since \(T\eta=\rho=\alpha/10^5\), this is impossible. This proves (1).

The original [density result](activation_density.md) also allows nonselected **physical** slots having no positive-excess interval, provided their actual maximum prices are tight. Here the light slots must be bare or have the displayed genuine independent intervals. The proof gives no control on the sum of the widths in the tail, and no control on a distant price outside all good intervals. The all-bare case is consistent with (1).
