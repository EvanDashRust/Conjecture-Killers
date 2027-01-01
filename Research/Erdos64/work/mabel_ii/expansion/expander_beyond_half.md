# A strict gain beyond one half from a uniform path exponent

1 January 2027 UTC. This is a transfer using [the uniform path-packing result](radial_uniform_all.md#1-statement-and-order-convention) and the local [moment version of the folded apex argument](moment_apex.md). Its new ingredients are the [short-flow cut](expander_gate_slabs.md), the [mass version of the central construction](expander_physical_bags.md) and the [promotion of cuts in nested projections](expander_promote.md). The [separate half-rate proof](expander_half.md) needs neither the path exponent nor the local moment improvement.

## 1. Statement and constants

Use a numerical one-defect cutoff N, possibly infinity, under which no nonempty simple dyadic-free graph of order strictly below N with minimum degree at least two and at most one bivalent exists. Take \(0<\delta\le1/4\) no larger than the uniform exponent of [all-scale paths](radial_uniform_all.md#1-statement-and-order-convention), with its written dependencies. Put
\[
     \tau=\delta/4,\qquad e=\tau^2/10^5,\qquad
      \eta=e/8,\qquad \zeta=e/32,\qquad a_*=\frac1{2-\zeta}.
\]
Under the indicated inputs, for every simple dyadic-free X of order \(2\le u\le2N\) with d sites below degree three we obtain
\[
                  \boxed{\alpha(X)\ll d/u+u^{-a_*}.}              \tag{1}
\]
Thus \(a_*>1/2\) by a positive but unevaluated amount. In particular this gives expansion \(o(n^{-1/2})\) and balanced separators of order \(o(\sqrt n)\) at either order minimum. It is still an upper bound on expansion, not an absolute vertex ceiling. This argument does not use a strict **signed** interval slope at a large order. It uses the power improvement at the **armed** part of the one-apex calculation only. The uniform path exponent itself has separate arithmetic and ordinary slope dependencies.

First take X 2-connected. Use integer \(t\to\infty\) with expansion at least \(1/t\), put \(k=u/t\), \(L=\lceil\log_2(2u)\rceil\), and assume
\[
                t^{2-\zeta}\lesssim u\le t^{2+\eta},\qquad
                                  d\le C k .                    \tag{2}
\]
It suffices to rule out growing sequences with \(d/k\to0\). A failure of (1) would permit such a sequence by \(t=\lceil1/\min(1,\alpha(X))\rceil\), with \(t=o(u^{a_*})\) and \(d=o(k)\). The case \(u>t^{2+\eta}\) and bounded t are already excluded by [the half-rate theorem](expander_half.md) at a fixed exponent strictly between \(1/(2+\eta)\) and \(1/2\).

## 2. The path budget

All paths in any subgraph of X are paths of the original 2-connected X. For m disjoint paths their total order is bounded by
\[
                   C' u ((1+d+m)/u)^\delta                      \tag{3}
\]
by the uniform estimate and \(u\le2N\). Set \(r=\lceil t^{1-\eta}\rceil\). The number \(P_r(X)\) of disjoint paths of order at least r obeys
\[
                          P_r(X)\ll k t^{-\delta+\eta}.         \tag{4}
\]
Indeed test first just \(\lceil k\rceil\) paths if necessary, and divide (3) by r. All uses below take the paths in the original X, not in a graph whose low count was recomputed after deleting high-degree vertices.

The clipped path budget of [the distance proof](signed_power.md#2-an-arbitrary-number-of-deficiencies-in-a-2-connected-host) uses the maximum over disjoint paths of
\[
                        \sum_P\min\{|V(P)|,t^2\}^{1+\tau}.
\]
It is \(O(u)\) on X. Indeed the number of disjoint paths of order at least s is
\[
                  O\left(u s^{-1/(1-\delta)}
                          +u t^{-\delta}/s\right)
\]
by (3), splitting at \(m=k\). Sum on dyadic s up to \(2t^2\) since \(1+\tau<1/(1-\delta)\) and \(2\tau<\delta\). This budget is superadditive over vertex-disjoint subgraphs.

## 3. Short protected trials

Use the [physical-mass two-round skeleton](expander_physical_bags.md), including anchor inheritance, private openings of order at most \(8t\) at a working rate \(1/(4t)\), and the weighted four-choice test. Choose \(\theta\) irrational with \(e/20<\theta<e/16\), and the following scales, rounding up:
\[
 \begin{aligned}
      R &= rL^{22}, & M_0&=r t^\theta L^{29}, & M_1&=r t^\theta L^{31},\\
      f&=k/L^9, & K&=k/L^{12}, & k_i&=k/L^{16+4i}\quad(0\le i\le3).
 \end{aligned}                                                   \tag{5}
\]
In particular \(r t^\theta L^c=o(k)\) for every fixed c since \(\zeta+\theta<\eta\). Simultaneously stabilize the genuine link integer and the [ordinary price lists](stable_palette.md#2-costs-for-actual-physical-cycles) through R. An operation may explicitly cost f sites and use the fixed-floor cumulative prunings. There are \(O(L^2)\) restarts. Thus the explicit count through one trial is \(q=O(k/L^7)\), \(qL=o(k)\) and the surviving implicit boundary costs at most \(q/3\). These estimates are unchanged even if additional cleaning choices are made within the permitted operation. The stable integer H satisfies \(H\le2r+2\) by the doubled-link divisibility in any cleaned working trial. Indeed at least one cleaned restriction is permitted by (4).

Use the rank-protected trees of [the shield construction](expander_shield.md#3-a-hierarchy-with-one-permanent-buffer) with capacities K and \(k_i\) of (5). Make the [short tree and law choices](expander_compressed.md#3-short-buffers-despite-large-ranks) at radius r. Here is the scale check, replacing the larger old lower bound on k. In any graph of order \(u-o(u)\) and expansion \(\gtrsim1/(tL)\) the [averaging proof](expander_sparse_buffers.md#2-a-near-uniform-endpoint-from-most-individual-starts) produces a ball of radius r missing \(o(u)\) sites. The number of rounds is \(O(tL^4)\), each with \(O(k)\) disjoint paths, and their total expected average length \(O(t^{1-\delta} L^4)=o(r)\) by (3). The full ball is unavoidable at the ranks in (5). In any rank flow to a half-sized target the number of paths longer than r is \(O(P_r(X))=o(k_3)\) by (4). Retain the short paths to build the trees and diffuse laws. Thus tree diameters are \(O(r)\), law lengths at most r, site visit probabilities at most two divided by the corresponding rank, and endpoint probabilities at most \(3/u\).

All the simultaneous suffix and moving reset arguments of [the shield §§4–5](expander_shield.md#4-simultaneous-protected-suffixes) now use off-tree **path** reservations of size \(O(rL^{23})=o(k_3)\) per nonextension step. Total reservations are at most \(M_1+o(M_0)=o(K)\). The auxiliary joins choose endpoints in a radius-r bulk ball of the fresh pruned joining subgraph, so have length \(O(r)\) including tails and tree portions. The same ball argument permits the reset's new prescribed root, choosing it in a fixed large ball before forming its new prefix tree. The auxiliary prunings at inverse rate \(O(tL)\) have hole budgets \(O(k_0+rL^{23})\) and \(tL(k_0+rL^{23})=o(u)\). No geometric bound on the entire order of a protected buffer is needed.

For any arithmetic request, initial pair query or optional-visit test, first obtain the current P from its separator and actual reservation lists. Clean it by [the gate-slab procedure](expander_gate_slabs.md#4-a-cleaned-graph) with \(b=12\), including the private paths. In the arithmetic contradiction allow also the root returns of [the promotion proof](expander_promote.md#3-restarting-at-the-right-layer). These are part of the permitted explicit deletions in the trial. In every case they cost \(O(P_r(X))\) up to constants at the finitely many chosen exponents. Even if paid separately at \(O(t^\theta L^2)\) activations the total is \(o(f)\) by (4). In the later no-switch extension use the ordinary protected joins and resets only, with no new gate cleaning. The cumulative budgets from (5) therefore suffice. The cleaned P remains a high-order subgraph of the original working trial and all protected-law endpoints can still land there.

## 4. The exits without a long network

Here we justify the shorter operation bound in §3, including two changes where an unqualified substitution of r for t would not work.

An ordinary request uses one simple cycle with at least three current anchors. A fresh-label position test can instead use the [specified augmented cycle](theta_prices.md#3-licensing-every-offer) with its sites in P as allowed starts. Initial queries or optional label visits use rank two with at most two links suppressed, as in [the original pair test](expander_two_fifths.md#3-actual-exits-and-updating-a-path). The required starts after these suppressions have the giant property by [the mass four-choice result](expander_physical_bags.md#3-two-edge-choices-with-physical-giants). An optional visit may use the entire ordinary path between the chosen poles as starts. At rank p equal to two or three, after at most \(p-1\) ordinary losses some allowed start lies in the giant. In the augmented case this follows by the unused portions of the same two links in the station proof. For agreements between anchors used in this argument, apply [mass inheritance](expander_physical_bags.md#1-use-the-whole-physical-order-in-the-second-round) also to the augmentation inside E: deletion of at most two sites leaves its surviving nodes joined to the surviving older skeleton. That older skeleton after these losses still meets the physical giant. A newly visible augmented node therefore cannot be inside a part of E with at most two exits. This avoids relying on an anchor count exceeding t.

For the chosen p protected buffers take sixteen disjoint sampled suffixes per buffer, as in the original test. Require the ordinary law endpoints to lie in the current cleaned P, or its graph with the prescribed one or two openings suppressed, denoted J. Each suppressed opening has order \(O(t)=o(u)\) and the endpoint distribution is bounded by \(3/u\). For every loss of at most two ordinary vertices insist that each buffer has at least eight samples ending in the surviving giant of J. A fixed loss misses \(O(t)\) sites and the union-bound cost is \(O(u^2(t/u)^8)=o(1)\) by (2). Apply these tests before choosing the samples. Also require the suffixes to avoid the actual specified passage through the openings when there is one, including its poles, in the initial pair or optional test. This costs \(o(1)\) by its **path length** \(O(r)\), using the cleaned graph. There is no claim that the suffix misses every vertex of an opening of order t. It may visit unused sites there, still avoiding the actual passage that will be installed.

For each buffer, and for each sublist of its sixteen endpoints obtained by discarding at most two, there exist p disjoint paths **in J** from the allowed starts to this sublist. Indeed the giant tests imply feasibility by vertex Menger. This is an ordinary terminal-set problem of [the gate-slab lemma](expander_gate_slabs.md#1-the-cut-alternative), even in the suppressed J. Take p paths of total length \(O(rL)\) for each of the constantly many such demands. Form the union of all these paths and all sampled suffixes, giving each buffer one unit gate accessible at its suffix ends. There are p disjoint paths from different allowed starts to different gates in this very union. After fewer than p ordinary or gate losses choose a surviving gate. Drop the at most two suffixes of that gate meeting a loss. At least one of the p prechosen ordinary paths to the remaining list avoids the losses, and its final suffix is intact. A walk suffices for this cut test. Menger in the union gives the required simultaneous paths, of total length \(O(rL)\) by the union's order. A tree is first reached at the prescribed contact on its corresponding suffix. Trimming at last cycle or ordinary path visits preserves disjointness. This proof does not estimate the lengths of a min-cost flow using extra directed tail edges by a theorem for ordinary subgraphs.

All initial and optional passages, and both alternatives of one switch, need only actual site reservations. In initial queries the chosen return must miss the specified physical passage away from its two ends. The ordinary paths in J avoid the entire suppressed openings, and the sampled suffixes avoid the specified passage by construction. Reserve that actual passage, any unused alternative and the off-tree exits. No later part of the construction has to avoid the unchosen parts of these two openings. The simple-cycle and residue proofs use only the actual reserved sites. In particular later returns meeting some unused portion of an opening are still valid E paths with the same anchor residues. The same convention applies to the provisional returns for ordinary switch divisibility. These are the reasons no charge \(O(t)\) per operation or probability bound \(O(t/k_3)\) is needed.

Finally the [short geometric checks](expander_promote.md#1-short-geometry-in-the-current-graph) apply at each current cleaned P. A lifted simple cycle through price R therefore gives its three genuine arc differences with the shorter access cost. Any doubled individual true price is licensed by the short theta in that proof, because all true options cost \(O(r)\), and the short position tests are licensed as well. At each cleaned P the **ordinary** offers through R have gcd H. To see that their gcd divides H, apply [the short-cycle lattice proof](expander_finite.md#2-geometry-and-the-integer) with the smaller price bounds. A representative edge and two disjoint alternative routes cost \(O(rL)\) including the representative. The three cycle identities give its doubled price. Choosing a different transit in place of the representative gives every option difference. The shortest tree on the anchor graph at actual minimum prices has height \(O(rL)\), since the physical diameter has that bound. Thus the fundamental cycles with these representatives fit the cutoff too, giving the remaining lattice tests. Conversely each ordinary difference is divisible by H by the provisional closure with all exterior visits disabled, as in [the offset proof](expander_activation.md#4-before-learning-that-h-has-an-odd-factor). The link integer is unchanged from E by stability. The short gcd proof is needed only in this cleaned P, even if E itself had longer transits. Earlier E prices through R remain signed sums of \(O(L)\) current ordinary offers by the original stabilization. Once a single request is certified, all committed actions are made in the final cleaned root P, using one actual offer at a time. The successive child graphs are only a price comparison.

## 5. Selecting a paid chain

Fix \(0<x<y\le1/2\), \(A=t^x,\ B=t^y\). The claim is that an allowed restriction of this trial supplies a positive signed sum of \(O(L)\) offers in \([A,B]\). If not, start with the cleaned root and work under the failed request in every further allowed cleaned restriction. Declare a heavy link exceptional by the same three tests as [the half-rate argument](expander_half.md#2-the-middle-prices): a surviving implicit boundary contact in its opening, a usable omitted label confined to one opening, or at least \(d_e/\sqrt B\) original low sites internally at true minimum \(d_e>B/2\). At the root this costs \(o(k)\), **also after recomputing** the tests in any returned restriction, by the cumulative explicit and boundary bounds. All other heavy links have \(o(d_e)\) reached sites on their minimum passages by the position test of §4.

The [promoted comparison](expander_promote.md#3-restarting-at-the-right-layer) and its short geometry yield a simple cycle of the final cleaned root with no exceptional heavy edge, total heavy price \(\gtrsim rL^2\) and total light cost negligible relative to this. The earlier price tests needed there all have cost at most \(rL^{10}\), well within R. Omit one heavy edge and use [the literal physical chain](expander_half.md#3-the-physical-chain). This omits \(O(r)\) actual price, negligible. Its sum distance after deletion of the actual earlier labels Y and its low cost before deletion obey
\[
           D\gtrsim rL^2,\qquad z=o(D),\qquad
                                  |Y|\le t^\theta L^{10}.        \tag{6}
\]
The bound on z counts the light connectors, the poles, original heavy marks and reached sites on the true chain. The number of heavy visits is \(O(D/B)\).

For the bounded request, suppose there were failing cutoffs \(B\to\infty\) arbitrarily slowly at \(A=1\), as in [the bounded request proof](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial). Every edge is then heavy. Declare the same exceptions. After a single fresh pruning off their poles, project a cycle with \(\Omega(k)\) edges back to the cleaned root, using [the mass bags](expander_physical_bags.md#2-bags-with-physical-masses). Its price is \(\gtrsim k B\gg rL^2\), and all its heavy edges avoid the exceptions. This yields (6) too. No shrinking-exception iteration at a nonpower ratio is used.

## 6. The armed count using the host's path budget

The earlier finite-bin test at only the physical vertex order may lose too much in (6). Use the **clipped** budget of §2 and the [moment deletion construction](moment_deletion.md#2-bins-with-sparse-cuts). We detail the parameters because the bin scale here is chosen independently of \(u/(1+|Y|)\). Write
\[
   H_b=\lceil t^{1-3e}\rceil,\quad R_b=\lceil H_b^{1-\tau/8}\rceil,
   \quad M_b=\lfloor H_b^e\rfloor,\quad
                         \xi=10e,\quad e'=e/20 .
\]
The exponent e is exactly the e of §1, so the inequalities for the local [moment apex argument](moment_apex.md) have the same numerical margins. In place of the three bin inequalities of the moment deletion proof we have
\[
 \frac{u}{R_b^{1+\tau}}=o(D),\qquad
 \frac{u}{H_b^{1+\xi}}=o(D),\qquad
       (1+|Y|)M_b L^{1000}=o(D/H_b).                             \tag{7}
\]
Indeed these follow from
\[
 \begin{split}
 (1-3e)(1-\tau/8)(1+\tau)&>1+2\eta,\\
 (1-3e)(1+10e)&>1+2\eta,\\
    \theta+(1-3e)(1+e)&<1-\eta .
 \end{split}
\]
All hold by \(0<\tau\le1/16,\ e=\tau^2/10^5,\ \eta=e/8,\ \theta<e/16\).

Use the shortest physical chain passage after Y deletion. In each \(H_b\)-edge bin use the central interval \(J=[2R_b,H_b-2R_b]\) and middle \(I=[3R_b,H_b-3R_b]\). Off the entire geodesic take the neighborhoods of I to distance \(\lfloor R_b/2\rfloor\). They are disjoint between bins, and all their contacts with the geodesic are in J. The cuts to their outer layers have total size \(O(u/R_b^{1+\tau})=o(D)\) by Menger and the clipped budget, since \(R_b<t^2\). Keep the connected bin graph with its cut neighbors as in [the sparse-cut proof](moment_deletion.md#2-bins-with-sparse-cuts). The total cost of its marks, including the old z sites, cuts and margins, is \(o(D)\).

Discard bins of clipped budget exceeding \((H_b/2)^{2+\xi}\), costing \(o(D/H_b)\) bins by (7). In every surviving bin the clipped budget is the full moment budget, since
\[
                   (H_b/2)^{2+\xi}< (t^2)^{1+\tau}
\]
eventually, so even one path of order at least \(t^2\) is impossible. Original order tests with a temporary folded site reaching N discard only \(O(1)\) bins by disjointness and \(u\le2N\). Also \(|Y|=o(N)\) by (6)–(7). A failed label fold gives an actual dyadic opening between distinct Y sites. The power projection rules out more than \(O(|Y| L)\) such failures. Thus the local comparison orders and full-star hypotheses are exactly those of [the powered bin test](moment_deletion.md#3-why-the-ordered-pricing-argument-still-applies).

Use only the sparse-bin exclusion and the armed count in §§3–4 of that proof. The true through maxima are below \(H_b^2\), the local budget is at most \(a^{2+\xi}\) at bin distance \(a=H_b-4R_b\), and the same grouping, correction range, one-apex accesses and placements apply with \(e,e'\) in place of the corresponding small exponents. The grouping losses there are absorbed by the last inequality of (7). In particular essentially all geodesic steps belong to surviving bins whose through cores after deleting the folded site have \(o(H_b)\) internal bivalents. This uses the local moment argument including its powered matching and end-access transfers. No subsequent argument turning an unarmed bin into a signed interval with positive excess is used.

For partial heavy visits these bins have one difference from the [level-bin proof](expander_chain_scale.md#4-partial-link-visits-suffice). They have been built off the entire geodesic, so they contain **no** site of that geodesic outside J. Consequently the fixed preceding and following sites on a cut heavy visit cannot be met by an alternative inside the bin. All edges in the bin are in the actual chain after deleting Y, with the same series order of contacts, so the local through restriction and bivalent accounting apply unchanged. Omit partial visits shorter than
\[
                             \min(\sqrt{A H_b},B/4).
\]
There are at most two per bin, at negligible total cost since \(A=o(H_b)\). The retained threshold divided by A tends to infinity, even on the bounded-request contradiction. Some surviving heavy visit has \(o(l)\) internal bivalents at its length l, since ends of visits and all lost portions together are negligible. Its order is at most \(8t+2<N\). As in [the original cardinality comparison](expander_half.md#3-the-physical-chain), linear ordinary terminal cardinality contradicts the doubled price-difference exclusion on that one actual link. This proves both requests.

Above \(y=1/2\) one may use [the separate-link proof](four_ninths.md#2-a-gap-with-upper-exponent-greater-than-one-half) without its former hypothesis \(k\gg t\). Here is why. The [packing comparison on separate openings](long_links.md#2-exposing-the-right-comparisons) uses \(m=\Omega(k)\), \(w\le u\), \(w=O(mt)\), \(h=O(m)\), \(D\gtrsim m t^y\), \(z=O(k)=o(D)\), \(h=O(u/t^y)=o(N)\). All hold at (2). Its bin exponent between \(1-y\) and y and its whole-link sum of fixed-bin price counts need no lower bound on k relative to t. Thus only \(o(k)\) heavy links can occur. The short-class incidence argument there needs treewidth \(\Omega(k)\) and \(A=o(k)\). The first is supplied by the mass bags. For the second we will only use those upper-price requests with \(x<1-\zeta\).

## 7. Activation and stop

Use the ratio sequence \(y_1=\theta,\ x_i=y_i-\theta/2,\ y_{i+1}=x_i+\theta\), stopping at the first \(x_i+\theta>1-\eta\). Choose \(\theta\) also avoiding equality at this threshold, possible by avoiding a countable set. Thus all \(y_i<1-\eta\), every \(x_i<1-\zeta\), and at the last stage \(R/t^{x_i}=o(t^\theta)\). The first grid uses the bounded request of §5. The [signed extraction](expander_signed_scale.md#1-an-adaptive-batch) and [offset controls](expander_activation.md#3-coarser-scales-with-arbitrary-offsets) work with \(O(t^\theta L^2)\) actual renewals at fixed exponents. This accounts for every previously consumed label in (6). Each renewal may choose its final cleaned trial graph before selecting its one actual switch. All these possible trial restrictions are covered by the same stabilized price transfer beginning at E. The physical contacts, reservations and costs from §§3–4 give a total short charge \(O(r t^\theta L^{24})=o(M_0)\). As in [the prescribed return proof](expander_finite_test_rate.md#3-installing-the-test-and-paying-low-sites), positive extensions and final joins of cost \(o(R)\) finish the requested prices from \(M_0\) to \(M_1\), with all reservations through every prefix and provisional closure bounded by \(M_1+o(M_0)\). There is no new cleaning bill for the unrestricted number of no-switch extensions.

These returns are needed at a single closing link and at a chosen pair at bounded H. In either case use a cleaned P at the initial two held contacts. An actual closing link exists at price \(O(r)\). Its poles after the single suppression pass every further one-site giant test by 3-connectivity of the skeleton and the physical size argument. This gives all cycles of price divisible by H between \(2M_0\) and \(M_1\), forcing H to have a nontrivial odd part. For bounded H a repeated signature with a common label on two links yields an exterior passage of price \(O(r)\) at the desired residue, using the opposite-sign choices of [the weighted two-link test](expander_physical_bags.md#3-two-edge-choices-with-physical-giants). Its label is outside E by the usual corrected-path comparison, before actual installation. There are eventually more than 2000 consecutive exponents in the return range even after paying \(O(r)\), sufficient for \(H\le2000\). The return misses that specific exterior passage as required in §4.

For \(H>2000\) apply [optional batches](optional_batches.md) before the new signed activation, using the clean version with **every** link containing an original low site charged. The two orientations are both available by the weighted test. A repeated label is exterior to E by the opposite-sign residue, so either choice uses the same physical rules in §4. At every step use a cleaned trial. The number of optional visits is \(O(L)\), and their total cost is \(O(RL)\). The phase with the desired dyadic residue is impossible by the same price completion. At the stopping certificate use [the fold and signature counts](expander_finite.md#7-paying-for-all-original-low-sites) with the actual link sizes. Every individual folded test has order at most \(8t+3<N\) and \(q<N\). Thus another \(O(qL)=o(k)\) anchors suffice for the exceptional lists and matching covers in the two modulus cases.

One change in the final two-image argument is necessary. Every **power arm** used there now has length \(O(r)\) by private cleaning, including its terminal edge. Folded arms are opened to their original labels. The maximum number of different exponents is still \(O(L)\). In the large-H case the two-image argument on surviving uncharged paths therefore uses the first dyadic above twice this shorter arm cutoff, of order \(O(r)\). Its count with at most H previously used labels bounds the logical path length by \(O(r)\), not \(O(t)\). At bounded H the remaining uncharged links are all discarded. Delete the exceptional anchors and both ends of all charged links. A depth-first decomposition in the surviving skeleton now has height \(O(r+1)\). The [physical mass transfer](expander_physical_bags.md#2-bags-with-physical-masses) gives a balanced separator of size
\[
                         2d+o(k)+O(r)=2d+o(k).
\]
Its order must be \(\Omega(k)\) by expansion. This rules out \(d=o(k)\), proving (1) in the 2-connected case.

Finally if an unrestricted sequence violated (1), its inverse expansion t would again satisfy \(t=o(u^{a_*})\), and \(d=o(u/t)\). The [one-joint reduction](expander_power.md#5-removing-the-block-assumption) leaves a 2-connected block of order \(u-o(u)\), at most d low sites and expansion at least \(1/(2t)\). Indeed each private first-round group has order at most t and contains an original low site, or it would give a one-defect test of order at most \(t+1<N\). The resulting block would violate the just-proved estimate. This finishes (1) at the stated uniform inputs. No stronger bound on all paths in arbitrary **disconnected** blocks has been used.

## 8. Finite controls and restart

Run `python -B expander_slab_checks.py` with NetworkX. The [finite script](expander_slab_checks.py) computes minimum integral flows, duration potentials and actual cut sizes on 36 slabs. It verifies both retained sides of the cuts, tests 720 separate endpoint linkages assembled into 24 simultaneous three-gate fans, and checks the strict exponent margins at 400 rational parameter pairs. [Receipt](expander_slab_checks.txt). It does not certify the asymptotic projection or arming estimates.

For a restart, the new proof sequence is [gate slabs](expander_gate_slabs.md), [physical bag masses](expander_physical_bags.md), [nested promotions](expander_promote.md), then §§3–7 here. The base price mechanism remains [cycle growth](expander_growing_cycle.md) with [collective exceptional contacts](expander_nested_loss.md). In particular read [the ordered moment-bin test](moment_deletion.md#3-why-the-ordered-pricing-argument-still-applies) only through the armed count and check [its apex budget](moment_apex.md) and [the uniform path theorem](radial_uniform_all.md) at the true comparison orders. If those stronger inputs are unavailable the [independent sub-half proof](expander_half.md) is the fallback.

For the [subquadratic full-star extraction](expander_subquadratic_partition.md), use the structural stop at the central 2-connected block even when it has linearly many marks relative to its expansion bill. The [large-block escape](expander_subquadratic_escape.md) uses the additional fixed-modulus and damaged service inputs identified there.
