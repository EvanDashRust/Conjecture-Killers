# Every common-power source has actual lower-scale passages or pays supercubic order

2 January 2027 UTC. This combines the [source test](shared_same_power.md), [short residue lists](expander_sparse_prices.md), [prescribed-edge threshold](expander_rich_class.md), [interval holes](shared_price_holes.md) and [the full-hull progression](expander_foot_bank.md). At the cost threshold below we remove both the conditional existence of paths and the parity qualification from the narrow-scale conclusion.

## 1. Statement

Use the setting of [the actual common power](shared_same_power.md#1-statement), including the uniform sublinear minimum there. There are \(c m\) or more stations in \([0,m]\) at fixed \(c>0\). Each has a true menu
\[
                       A_i=u_i+\mathcal L(E_i)
\]
at a single common true hub. Its fixed physical prefix has cost \(u_i=o(m)\). The true graph \(E_i\) is connected, simple, dyadic-free, of strict order below N, with at most three low sites. Its menu uses fixed terminals, \(\min A_i=o(m)\) uniformly, and all menus contain one common power comparable to m and have maximum at most m. Options at different stations have the indicated physical disjointness off their final hub. In particular no pair of prices at different stations adds with their station displacement to a dyadic.

Use the [guarded quotient exponent](radial_uniform_turn.md#1-parameters-and-statement) in \(p=1/(1-\delta),q=1+p>2\). Let n be the physical host order. If the source orders sum to \(O(n)\), as for these private sources, then either the cost scale
\[
                        n\gtrsim m^{1+q}/\ln^p(2m)             \tag{1}
\]
is met or there is the following simultaneous necessity. Precisely, on a sequence with the ratio of the left to the right in (1) tending to zero, retain \(\Omega(m)\) stations and a run of **consecutive dyadic scales** of diverging length, all with \(T=m^{1-o(1)},\ T=o(m)\), such that:

* For every retained i and every T in the run an actual terminal path Q in \(E_i\) has length in \([T/200,T]\).
* On **every** such path, in either parity, the union of all closed hulls of full off-Q components of span at most \(m^{1/2-\zeta}\) has \(o(T)\) sites, at each fixed \(\zeta>0\). Full means every open site in the component has degree at least three, and at least two Q contacts are used.
* The number of Q sites incident with any chord of span at most \(t=o(T)\) is \(o(T)\). This holds uniformly as \(t/T\to0\).

In particular all but \(o(T)\) sites of every one of these paths have no such short-range **full** attachments or chords. At most three nonfull components remain, but a nonfull component could have many contacts. No assertion is made that the paths at different scales in one source can be installed together.

## 2. A cheap interval and actual scale crossings

Keep a positive fraction of stations on which \(v_i=|E_i|\ll_c n/m\). Thus uniformly
\[
                     v_i=o(m^q/\ln^p(2m)),\qquad
             \Phi(v_i)=v_i^{1/q}\ln^{p/q}(2+v_i)=o(m).
\]
Each actual through core contains a path of order \(\Omega(m)\) by the common power. Apply [the sparse-price lemma](expander_sparse_prices.md#1-statements) at any fixed number j of changes. It gives j consecutive unit changes inside a true terminal passage, with every price, including the fixed prefix, at most \(\min A_i+O_j(1+\Phi(v_i))=o(m)\). Thus for every fixed modulus g and residue there is a price in that residue of size \(o(m)\). By slow diagonal selection choose one common \(D=o(m)\), tending to infinity, that bounds such prices for all moduli through a growing cutoff, and also bounds all prefixes and the maximum minimum-basis lengths of the sources, by [the same estimate (1)](expander_sparse_prices.md#1-statements).

We detail why the actual terminal prices cannot skip **any** intermediate scale \(D\ll T\ll m\) with diverging ratios. Take the terminal through core, omitting a direct edge between terminals if present. Use a marker edge between the terminals. This graph is 2-connected; alternatively keep the direct edge as marker when already present. All real cycles of a generating list in the original source separate over its through core and hanging parts. In the case without a direct edge add just one generator, the marker with an original shortest terminal path. Thus the augmented core is generated through length \(D+1\), including when the original list had no cycles. When the marker is an existing edge, just use the original core. The circumference is at least the common-power price minus the prefix, hence \(\Omega(m)\). In any 2-connected graph such a generating list puts all edges in one overlap class by the [basis-connectivity argument](two_shores.md#4-the-initial-mixed-cycle).

Apply [the threshold-through-one-edge lemma](expander_rich_class.md#1-crossing-a-price-threshold-while-keeping-one-edge) at B equal to T and the marker as prescribed edge. Its hypothesis \(D+1\le T/100\) holds eventually. A simple cycle using that edge costs between \(T/100\) and T. Removing it yields an actual terminal path of length between \(T/200\) and T. There is no one-defect or dyadic test on the newly marked graph.

## 3. Progression holes at every fixed step

The cheap prices of **all** residues extend [the hole proof](shared_price_holes.md#1-a-finite-bound-without-graph-order) to steps which need not be powers of two. For a dyadic \(T'\le2m\), let \([a,b]_g\) be any g-step progression in \(A_i\cap[1,T']\). In the station-coordinate class of i modulo g, no other station lies to its right at displacement
\[
                    t\in[\,2T'-b-1,\ 2T'-a-D\,],
                          \qquad t\equiv0\pmod g .
\]
Indeed such a station j can choose a cheap actual price \(d_j\le D\) in the residue of \(2T'-a\) modulo g. Then \(2T'-t-d_j\in[a,b]_g\) gives a forbidden dyadic using the real station segment. The chosen low price may depend on i, which is allowed. Use \(T'\ge2\) to keep the displacements positive.

For each fixed \(g,\epsilon>0\), at scales \(D+g=o(T')\) the total number of station-scale pairs with a g-step progression of diameter at least \(\epsilon T'\) is \(O_{g,\epsilon}(m)\). In fact the missing positions give, in the rescaled station class in \([0,5m]\), a gap of at least \(\epsilon T'/(2g)\) positions within distance \(2T'/g\). At one scale each maximal gap of size v can be charged from \(O(T'/g)\) earlier positions. Sum over \(T'\le2gv/\epsilon\) and then over the disjoint gaps in each class. There are only g classes.

Put \(J=\log_2(m/D)\to\infty\). Take the dyadic scales T between \(2^{-\sqrt J}m\) and \(2^{-\sqrt J/2}m\), so that \(D=o(T),\ T=m^{1-o(1)},\ T=o(m)\). In the preceding estimate use \(T'=4T\), taking just scales with \(4T\le2m\). Partition the list into successive runs of length \(\lfloor J^{1/4}\rfloor\), dropping a possible shorter tail. For a fixed cutoff g and fixed tolerance the average number of exceptional station-scale pairs per run is \(o(m)\) by summing over steps up to g. Let the step cutoff increase and the tolerance decrease sufficiently slowly, still with this average \(o(m)\) and within the available cheap residue choices. Choose a run and discard any station with an exception anywhere on it. Thus no progression of any fixed step at any retained station has diameter comparable to T below \(4T\), uniformly over this same run.

For a true path of cost \(T/200\le d\le T\), the threshold \(t=m^{1/2-\zeta}\) has \(tm=o(T^{3/2})\). The [contact-hull conclusion](expander_foot_bank.md#1-input-and-progression) would give a progression of step one or two and diameter \(\Omega(T)\) at a positive-proportion union of full hulls. Its prices including the prefix are at most \(2T+D\). This contradicts the chosen run. Both parity classes are excluded.

## 4. Chords at all scales below linear

Suppose along a subsequence Q has \(\Omega(T)\) different sites incident with chords of spans at most \(t=o(T)\). Take consecutive disjoint groups of \(r=\lceil\sqrt{(1+t)T}\rceil\) Q sites with a random shift, dropping the two short end groups. Then \(r\to\infty,\ t=o(r),\ r=o(T)\). For each such site keep one witnessing chord. The expected loss at group boundaries and ends is \(O(T t/r+r)=o(T)\). Fix a shift retaining \(\Omega(T)\) different chord ends with their partners in the same group.

On each full group keep just its path and the chosen chords. Its path is **longest** in this smaller test because every vertex already lies on it. By the [common-price ear count](../../astra63/power_ear_count.md#1-two-kinds-of-private-ears) at price one, the number of distinct terminal prices minus one is at least an absolute positive constant times the number of retained chord ends there. Use one per distinct left tip and reflect for the right tips. These edge sets are genuine subgraphs and a family of chords has empty open interiors.

Consequently \(\Omega(T/r)\) groups have at least \(\lambda r\) excess prices each for a fixed \(\lambda>0\). Indeed every group has at most r sites, and there are \(O(T/r)\) groups. Each corresponding menu has positive width below r and difference gcd at most \(1/\lambda\). Keep a common such g on \(\Omega(T/r)\) groups. Translate their minima and divide by g. Their width sum is \(\Omega(T)\), the largest width \(O(r)=o(T)\), and their excess cardinality sum is \(\Omega(T)\), with fixed factors allowed for g. Uneven addition gives a g-step progression of diameter \(\Omega(T)\). Freeze all other Q portions. Since the groups contain no vertices outside Q, every resulting path has price at most d before restoring the fixed prefix. This contradicts §3. The use of an arbitrary fixed g, as opposed to only an even-step test, is important for these partial chord systems.

## 5. Finite checks

Run `python -B expander_scale_checks.py` with NetworkX. The [script](expander_scale_checks.py) verifies 9,289 displaced residue tests, 1,793 through-core basis checks with or without an existing marker, and 8,689 cut charges on short chords. [Receipt](expander_scale_checks.txt). The tests do not evaluate the separate physical order thresholds.
