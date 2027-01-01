# Finite-test expansion exponents up to two fifths by charging just the traversed chain

1 January 2027 UTC. This improves [the three-eighths transfer](expander_finite_test_rate.md). There are three changes. Charge the order of the **one physical chain** at its actual cost per heavy link. Allow a geodesic test bin to end inside a heavy passage and extend from its test terminals using the original unchanged shortest path. Omit a cheapest heavy link on the cycle. Its cost is negligible even when the total heavy price is below \(u/t\).

## 1. Result

Let N be a numerical cutoff such that no nonempty simple dyadic-free graph of order strictly below N has minimum degree at least two and at most one bivalent. Allow infinity. Fix
\[
                         1/2<\gamma<1,\qquad a=1/(2+\gamma).
\]
For every simple dyadic-free graph of order \(2\le u\le2N\) with d sites of degree below three,
\[
                \boxed{\operatorname{exp}(X)
                            \le C_\gamma(d/u+u^{-a}).}            \tag{1}
\]
The same full-star bound as in [the previous transfer §4](expander_finite_test_rate.md#4-full-star-consequence-without-block-escape) holds at this a. Thus at either actual order minimum the expansion is \(o(n^{-a})\) and a balanced separator costs \(o(n^{1-a})\) for every fixed \(a<2/5\), by taking a slightly larger exponent. This is a written deduction with the individual finite-test dependencies specified in [the armed-bin audit](expander_armed_only.md#2-which-price-results-are-actually-used) and [the preceding rate proof](expander_finite_test_rate.md#5-inputs-and-scope). It does not invoke the uniformity of ordinary multiplicative margin, any all-scale path exponent, signed power or the physical circumference power estimate.

Keep all physical and budget hypotheses of [the previous transfer §1](expander_finite_test_rate.md#1-estimate-and-scales) with the new \(\gamma\) and now \(1/2<\theta<\gamma\). In particular \(L=\lceil\log_2(2u)\rceil=O(\ln t)\), \(k=u/t\gtrsim t^{1+\gamma}\), and the number h of previously used exterior labels in any arithmetic trial is at most \(t^\theta L^{10}\). We prove the signed request of [§2 there](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial) for **all**
\[
                  A=t^x,\qquad B=t^y,\qquad 0<2x<y<1 .          \tag{2}
\]
The bounded positive request is unchanged. No new exponent or threshold is needed for that test.

## 2. Selecting the heavy parts

Assume the signed request fails for a trial with the data (2). Every link minimum is below \(A/2\) or above \(B/2\) by the theta test. Its prices admit no doubled difference in \([A,B]\). Use the exceptional vertices and the same live-station count of [the first transfer](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial). Add the poles of every heavy link containing at least \(B^{-1/2}d_e\) original marks internally, where \(d_e\) is the original through minimum. This costs \(O(d/\sqrt B)=o(k)\) poles since \(d=O(k)\). There is no need to bound the original marks by the eventual total heavy length.

After this preliminary deletion and a fresh pruning, lift a long cycle of the comparison skeleton and project it to T, as there. It has \(\Omega(k)\) logical edges. By [the quadratic diameter calculation](expander_geodesic_gap.md) every light component has diameter at most \(100A^2\), circumference below A and path length at most \(100 A^3\) in edges. Thus the projected cycle has
\[
                 j\gtrsim k/A^3\gtrsim t^{1+\gamma-3x}
\]
heavy edges, where \(1+\gamma-3x>0\) by \(x<1/2<\gamma\). Reoptimize its light runs inside the entire light components. Each component pays at most its number of visits times \(100 A^2\) plus twice the sum of its visit and forbidden counts times A by [the linkage lemma](expander_visit_cost.md#1-the-linkage-lemma). The only sites to forbid are the other heavy endpoints. The light components are vertex-disjoint. The total light price is \(O(j A^2)=o(jB)\), using **only \(2x<y\)**. This leaves all j heavy edges unchanged in a simple T cycle. No earlier excluded sites are used by the heavy edges.

Let D be the summed minima of the heavy edges. Thus
\[
           D\ge j B/2\gtrsim t^{1+\gamma+y-3x}.
\]
Omit a lightest **heavy** link, costing at most \(D/j=o(D)\). As in [the literal series construction](signed_shift_gap.md#4-a-single-physical-cycle-and-one-distance-measurement), keep the other heavy regions with their shortest paths, dropping the branches seeing still usable labels and restoring the actual earlier Y labels. Keep the light runs at their chosen minimum costs. Let F be this chain and \(F^+\) its union with Y and the indicated incidences. Thus \(F^+\) is a subgraph of the original X. Denote its order by w. In F the end distance is \(D'=D+o(D)\). The low count on F before deleting Y is \(o(D)\), since the visited heavy marks cost at most \(B^{-1/2}D\), the reached positions \(o(D)\), the light lengths \(o(D)\) and the number of logical contacts on the cycle \(o(D)\). In particular this calculation is uniform for \(D=o(k)\).

The private open part of every heavy link has at most \(8t\) sites. Since \(h\le t^{\theta+o(1)}=o(D)\) by (2) and \(\theta<\gamma\), we have
\[
                   w=O(tj+D+h)=O(D t^{1-y}).                    \tag{3}
\]

## 3. Geodesic tests at the smaller volume

Pick a fixed real b with
\[
               \max(1-y,x)<b<
                          1+\gamma+y-3x-\theta .                 \tag{4}
\]
The first lower constraint fits since \(3x<2y\). The second fits since \(4x<2y<1+y\). Take \(H=\lceil t^b\rceil,\ M=\lfloor H^\epsilon\rfloor,\ \eta=\epsilon/20\) with a sufficiently small fixed \(\epsilon>0\) below \(1/10\). Then
\[
       w H^\eta=o(D'H),\qquad
       (1+h)M\log_2^{1000}(4+H)=o(D'/H),\qquad A=o(H).             \tag{5}
\]
The first follows from (3) and \(b(1-\eta)>1-y\), the second from \(b(1+\epsilon)<1+\gamma+y-3x-\theta\). There is **no** requirement that H exceed t.

Run [the armed-only proof §§1–3](expander_armed_only.md#1-a-qualitative-part-of-the-deletion-argument) with the actual w in the mark and order sums and with distance \(D'\). Its bin, matching, station and ordered placement calculations require precisely the first two estimates of (5). The statement \(H/t\to\infty\) there was used only for discarding incomplete visits in its §4, which we replace below. If a bin even with its extra folded site has order at least N, discard it. Since the unfolded bins are disjoint and \(w\le2N\), at most four are lost for \(N\ge2\), which is negligible by (5). Also \(h/N\to0\) from \(h=o(D')\), since \(D'\le w\le2N\). All projection comparisons are strict. Thus all but \(o(D'/H)\) of the bins have through cores with \(o(H)\) internal bivalents, with uniform tolerances, after deleting the folded vertex. This conclusion has used only the armed count. We never assume a uniform proportional signed excess for the surviving bins.

## 4. Partial link visits suffice

Take the fixed chain geodesic. For each full bin, consider its H consecutive geodesic sites with the edge intervals of all link visits on this portion. A heavy visit between two different sites s,t' may be complete or cut by a bin end. Take its own through core in that link's intersection with this bin, between just s and t'. Its geodesic length l is the actual minimum. All its alternatives extend, with one and the same additive cost, to simple paths of the entire **original** link. Indeed concatenate the unchanged prefix and suffix of the chosen original minimum traversal. At a cut end those unchanged outside sites are strictly before or after the tested levels in the distance from the chain start. At an actual pole there is no extra part inside its link to attach. Thus no unchanged site can be repeated by a changed portion. No Y vertex is used.

Moreover this local through core is the restriction of the bin through core to this visit. The chain is genuinely in series. Any bin through route uses precisely its indicated sequence of link visits, each between the same two contacts. It cannot use a visit to an earlier or later link at a sole joint and return to that joint. Conversely a legal visit extends within the bin by leaving all other visits at their geodesic choices. Therefore every internal bivalent of a visit core is an internal bivalent of the whole bin through core. The end sites of individual visits will be counted separately.

Let \(J_*=\min(\sqrt{AH},B/4)\). Then \(J_*/A\to\infty,\ J_*/H\to0\). Every complete heavy visit has length above \(J_*\). Discard only the **partial** heavy visits of length below \(J_*\), at most two per bin. They cost \(O(J_*D'/H)=o(D')\) in total. The omitted edges at bin boundaries, the partial end bins, the unsuccessful bins and all light steps also cost \(o(D')\). Consequently the retained heavy visits have summed minimum length \(D'-o(D')\) and their summed internal bivalent count is \(o(D')\). Choose one of length \(l\ge J_*\) with \(o(l)\) internal bivalents.

This visit core has order at most \(8t+2<N\). Write p for its own maximum. The [ordinary terminal cardinality estimate](../../astra63/linear_terminal_unbounded.md#1-statement) gives at least \(c p\) attainable prices for large t, since \(p\ge l\to\infty\), even after adding its two local ends to the low count. But every price extends by the same unchanged cost to a true original link transit. No two can have doubled difference in \([A,B]\). Each interval of \(\lfloor B/2\rfloor\) consecutive integers contains \(O(A+1)\) values. Hence there are at most
\[
                    O((1+p/B)(A+1))=o(p)
\]
in all, using \(A=o(J_*)\) and \(A=o(B)\). This is the required contradiction. It does not require \(p\ge B/2\) for a *partial* visit. This proves all the signed requests (2).

## 5. Scale sequence

Keep the bounded request of [the first transfer §2](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial). For the other requests in (2) choose \(1-\theta<c<1/2\) so that no identity \(x_i+\theta=1\) occurs. Take \(y_1=\theta,\ x_i=c y_i,\ y_{i+1}=x_i+\theta\) while this is below one. Stop at \(x_i+\theta>1\), which eventually occurs since \(\theta/(1-c)>1\). The finite inequalities \(2x_i<y_i<1\) are exactly sufficient for §§2–4. The last request pays \(O(t^{1-x_i}L^{22})=o(t^\theta)\) batches to reach the geometric range. All earlier successive ratios are \(t^\theta\). The [offset-preserving activation and partition](expander_finite_test_rate.md#3-installing-the-test-and-paying-low-sites) now use the same estimates for this \(\theta,\gamma\), since \(t^{1+\theta}L^{43}=o(k)\), \(u/t\gg t\) and \(a<1/2\). This proves (1) and the full-star consequence.

The two changes of scale are necessary. Keeping the original ambient order u rather than (3) in the bin volume loss, or throwing out both entire endpoint visits of every bin even when very long, would not verify this larger range of exponents.

## 6. Controls

Run `python -B expander_chain_checks.py` with NetworkX. [The finite checks](expander_chain_checks.py) independently optimize the three-rail costs, reconstruct the single simple cycles realizing the simultaneous triple sum, test connected rank prefixes and the signed on/off bookkeeping, and verify 1,374 scale choices in exact rational arithmetic. [Receipt](expander_chain_checks.txt). The graph fixtures for the geometry are not required to be dyadic-free. The checks do not certify the graph-theoretic ingredients of the one-apex matching.
