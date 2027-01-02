# A separate all-power route avoiding the proposed weighted multiplicative slope

2 January 2027 UTC. [Vivian 870](https://github.com/EvanDashRust/Conjecture-Killers/blob/c8ea84da/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-870.md) correctly points out the qualification on the [weighted physical comparison](../../astra63/weighted_damage.md). Here is an independent way to supply the **two crossing steps** in [the rank iteration](restart_power.md). It uses [the actual prescribed-cut argument](radial_cut_power.md#1-result), with the separate guarded local detour inputs below. It does not establish the general weighted assertion. It pays the extra label term in the prescribed-cut theorem by **physical order over the disjoint failures**, choosing its exponent after fixing the desired rank power.

## 1. A substitute on a family

Let X be simple, 2-connected, dyadic-free of order \(n\le2N\), with z original sites below degree three and the strict numerical comparison. Write \(L_D=\ln(2n)\) or \(\ln(2D)\) at the log convention being used, and suppose
\[
                       \tau_s(X)\ll z(1+L_s/s)+n s^{-q} L_s^A
\]
for fixed \(q\ge1\). Use pairwise disjoint connected induced domains as in [the aggregate statement](aggregate_intervals.md), at intrinsic distances \(d_i\ge D\) with its loss guard. Take as given the **price** estimates of the prescribed-cut argument, with coefficient \(0<\gamma\le1\) there; no slope at a weighted terminal is part of the transfer below.

Apply either [the original opposite-sphere trials](expander_sphere_middle.md#2-the-initial-interval-and-the-middle-crossing) or [the balanced-coordinate trials](expander_sphere_strict.md#2-a-crossing-localized-to-an-original-geodesic-site), with \(m_i\asymp d_i\) their respective fixed small fractions. In either construction request a crossing of length at least
\[
                           (2+\gamma/4)m_i
\]
and at most \(10m_i\) in the first construction, \(20m_i\) in the second.

In the second construction keep the same localization within \(20m_i\) of the original geodesic site. Then
\[
           \boxed{\displaystyle
                \sum_{\text{domains failing all three trials}} d_i
                             \ll 1+z+n D^{-q} L_D^A .}          \tag{1}
\]
We need this at sufficiently large D with \(D\ge L_D\) up to a fixed factor. In the global-log version for smaller D one can simply take a larger log exponent and use disjointness.

## 2. Strict order including the labels

For each failed domain, on each trial, take the low union component F with the real **exterior label incidences** restored, at cutoff \(a=\lceil(2+\gamma/4)m_i\rceil-1\). Here \(a<2.5m_i\). Nothing in the following parts of the crossing proofs needs any slope input.

* In the opposite-sphere case F is confined to the f band of width \(a\) above the first cut, including **both** classes of its labels. Every site lies on a low crossing starting exactly at that cut. The three cut coordinates differ by \(4m_i\).
* In the balanced case, even though there is no bound on the initial diameter of the open strip, [the short connector proof](expander_sphere_strict.md#2-a-crossing-localized-to-an-original-geodesic-site) confines all of F to the \(20m_i\) neighborhood. Its sites including the boundary ends of every retained crossing have balanced height in \([j-1,j+m_i+1]\), where j is the selected cut height. Again the three heights differ by \(4m_i\).

Thus at least one trial in the failed domain has \(|F|<N\) **including all its label sites**. This is stronger than the order check with two artificial ends. Keep this trial only.

The folded price argument and first-shortcut test show **all** crossing prices in F are at most a. The minimum is \(m_i\) because the original geodesic portion survives. Denote the number of actual labels by \(k_i\), and count missing X incidences at \(b_i\) different ordinary sites. The same short traces, fully inside the original domain by clearance, give
\[
                         \sum b_i\le2j_0+2\tau_{\lfloor cD\rfloor}(X)
\]
for \(j_0\) retained trials and small fixed \(c>0\), by the selected incidence projection. In particular incidence losses are paid by sites in the **common** 2-connected X. Write \(z_i\) for the X-low ordinary sites there, so \(\sum z_i\le z\). The \(F_i\) are disjoint graphs.

## 3. Charging extremely many labels

Use the [prescribed-cut estimate](radial_cut_power.md#1-result) on each retained \(F_i\) with
\[
                        \nu=\gamma/20,\qquad \alpha=1/(q+2) .
\]
Its open graph is the connected component used in constructing F, it retains genuine edges meeting that component, and every listed label is actually used. The two exterior classes need not be internally connected. The estimate gives one true crossing pair with interval excess at least
\[
        \gamma m_i-\nu\cdot 2.5m_i-C_{q,\gamma}
                       (1+z_i+b_i+k_i^\alpha).
\]
Since all prices are between \(m_i\) and a, the excess is below \(\gamma m_i/4\). Thus \(d_i\ll 1+z_i+b_i+k_i^\alpha\). Where the last term pays a sufficiently large fixed fraction, \(k_i\gtrsim d_i^{q+2}\). Consequently
\[
                  \sum_{\text{label-paid trials}}d_i
                       \ll D^{-q-1}\sum k_i\le nD^{-q-1}.
\]
Sum the remaining inequality. Terms \(O(j_0)\) are absorbed at large D and the rank hypothesis gives (1), as required.

## 4. Scope of the alternative

Use (1) at the current **fixed** q in each step of [the direct-start iteration](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start). It is exactly the aggregate error required in step 3 there. In particular:

* The original crossing is stronger than the \((2-\tau)m_i\) lower price needed by [the three-child proof](expander_sphere_middle.md#4-three-independent-children).
* In the strict step use \(\omega=\gamma/4\). The balanced crossing above has more than the required \(2+3\omega/4\) coefficient. Hence one can take \(\mu=\gamma/(4\cdot 10^5)\).
* No condition on \(k_i\) in an individual application to a large unknown graph is assumed. The large-label cost is no worse than the existing bound at the old q. The cutoff \(\alpha\) is fixed at that step. Thus all fixed-power conclusions and [the bounded supporting paths](expander_binary_intervals.md#2-linear-support-for-the-protected-test) follow on this route as well.

Here the added signed input can be taken literally to be the [connected estimate (2)](label_detour.md#1-statement-and-price-input) at every fixed tolerance, through its proper-cut application and the cited finite torso and transversal arguments in [the linear charge](radial_cut_linear.md) and [arbitrary label powers](radial_cut_power.md). The connected estimate has the separate guarded path through [one logical mesh](radial_uniform_logical.md), [ordinary strict-order detour](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance) and its indicated physical chain argument. The local rows there include the earlier [additive slope-two inequality](shared_margin.md#3-local-uniform-inputs-before-scale-selection) and the [ordinary damaged slope](shared_margin_damage.md#1-statement). These are distinct from assuming a multiplicative improvement for two *weighted artificial* ends. No strict assertion at a pair of weighted artificial ends is deduced from this argument.
