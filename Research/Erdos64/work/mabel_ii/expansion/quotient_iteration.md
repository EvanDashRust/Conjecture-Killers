# Iterating the physical distance threshold against cycle-space rank

2 January 2027 UTC. A minimum connected representative of a quotient has long portions that are locally geodesic. This makes the [aggregate lower bound on prices](aggregate_intervals.md) applicable to **those very portions**. Conversely the number of failures of protected pricing depends on the rank threshold. The two estimates can be iterated at any fixed finite depth with the same strict order convention. This improves the estimates even starting from the rank bound without a disjoint-path power.

## 1. A single step

Use all hypotheses of [aggregate intervals](aggregate_intervals.md#1-statement-with-a-reusable-input) at q and \(\theta\), including its version of the log factor \(L_d\). Put
\[
                         Q=1+\frac q{2-\theta}.
\]
Take any surjective linear map from the binary cycle space of X to a vector space of dimension h, \(1\le h\le n\). Take a connected subgraph H minimizing the number of edges subject to retaining the full image. Its rank is h and its cyclic support, meaning the m edges lying on a simple cycle in H, satisfies at a fixed finite exponent C
\[
              \boxed{\displaystyle m\ll 1+z+
                     n^{1/Q} h^{1-1/Q} \mathcal L^C .}          \tag{1}
\]
Use \(\mathcal L=\ln(2+n/h)\) in the local case and \(\ln(2n)\) in the global case. No estimate for the total length of the bridges of H is required.

Use [the elementary minimization proof](expander_quotient_support.md#2-a-replacement-in-the-kernel). It proves the rank statement and splits H into \(O(h)\) chains with interior degree two, including the convention for a single cycle. On one chain, any path off H from an interior point x, returning to a different H site, of price strictly smaller than the distance along the chain to its nearer end must return on this chain within its own price in coordinate displacement. This includes extra edges between H sites.

## 2. A constant coloring and independent changes

Set \(d=\lceil(n/h)^{1/Q}\rceil\). We may take d sufficiently large at the fixed parameters, since otherwise the hereditary linear edge estimate suffices. On each cyclic chain discard \(10d\) steps at either end and tile with successive d-step windows, leaving fewer than d additional steps. Short chains are discarded in full. At most \(O(hd)\) cyclic edges are discarded.

From a point in any of these windows, every X path of length at most \(4d\) to another H site stays on that chain at its H visits and pays for the net coordinate change. Split at the visits, using the preceding observation for each departure. Inductively before a step one is still at least \(6d\) from either end, so the required strict inequality holds. Consequently every window is an actual X geodesic. The closed X neighborhoods of radius d about the windows are disjoint after four-coloring by the index modulo four on each chain. Indeed any common site gives a path of price at most \(2d\) between the windows, impossible on different chains or at an intervening gap of at least \(3d\).

Use the graph induced on each such neighborhood with the original two window ends prescribed. Any site missing an X incidence is at distance at least d from the window. Thus each color qualifies for (2) of the aggregate theorem. Choose \(\epsilon<\mu/8\) there. The total length of failed windows is
\[
                    O(1+z+n d^{1-Q}L_d^B).
\]
Every successful window has a genuine interval with signed excess (upper endpoint minus twice lower endpoint) at least \(\mu d/2\), by rounding. It lies strictly in both open d-balls except for its two ends. Intrinsic distance bounds give the same strict upper bounds on X distances.

Open replacements on **all** successful windows are mutually disjoint, even with different colors. A common internal site would put the first left and last right window ends at distance strictly less than \(2d\), in violation of the net displacement bound. The open replacement for one window cannot use any H site outside its own open interval, since such a site would be at distance less than d from both ends. This verifies every physical use of a cycle even at a self-returning chain. The colors are only for accounting.

Keep every discarded or failed portion fixed at its original length, with signed excess minus that length. On a single simple H cycle every involved window occurs wholly. The sum of all the signed excesses there is strictly negative, since independent substitutions give simple X cycles at every price in the sum interval, and an interval reaching twice its bottom contains a forbidden power. Use one uniform binary even set of H. Decompose into simple cycles and add their inequalities, allowing zero for the empty set. Each cyclic edge occurs with probability one half by toggling a fixed cycle containing that edge. Windows occur as wholes in the even set as well as in each contributing cycle. Taking expectations gives
\[
              m\lesssim hd+1+z+n d^{1-Q}L_d^B,
\]
proving (1). There is no claim that toggling a cycle makes one long simple cycle, or that the replacement paths respect the original quotient.

## 3. Back to short-span codimension

Take the quotient by the short span through length s, of dimension \(h=\tau_s\). Any simple cycle in H has length above s by injectivity of the map on the entire cycle space of H. In the global version, use [the elementary girth bound](expander_sparse_prices.md#2-girth-in-terms-of-rank), giving \(h\ll m\ln(2n)/s\). The zero-rank case is immediate. For \(h>n\), the same support bound (1) holds by the hereditary linear edge bound, extending the proof at bounded d. Thus either the \(1+z\) term pays half or
\[
             h^{1/Q}\ll n^{1/Q}s^{-1}\ln^{C+1}(2n).
\]

Absorb the 1 of (1) in its power term at nonzero rank. This gives the input (1) of [aggregate intervals](aggregate_intervals.md#1-statement-with-a-reusable-input) again at Q with enlarged fixed log exponent.

There is also a **local logarithm** version when \(z\le n^{1/2}\). Use [the localized girth proof](basis_moment.md#3-localizing-the-girth-estimate) with the [explicit finite partition](expander_partition.md#1-partition-statement) at cutoff \(S=s^{12}\) when \(S<n\). Indeed the full separator and duplication bill there is
\[
            O(n s^{-4}\ln(2s)+z(n/S)^{1/6})
                          \ll n s^{-4}\ln(2s)
\]
since \(z\le n^{1/2}\) and \(s^{12}<n\). For \(S\ge n\) use the girth bound directly. In both cases the [five-class bound](radial_label_rank.md#1-prescribed-physical-connections-inside-each-component) gives at most eight edges per vertex on every subgraph for sufficiently large n. In the entropy estimate use \(\ln(a-1)\ge(a-2)/15\) for average degree \(2\le a\le16\). The exponent 12 instead of 9 only changes a log constant. Charge the few edges wholly in the separator at most eight per separator site and absorb bounded n by simplicity. Removing all bridges of H first, this gives
\[
                 h\ll m\ln(2s)/s+n s^{-4}\ln(2s).
\]
If \(h\ge n s^{-Q}\), then \(\ln(2+n/h)\ll\ln(2s)\), and otherwise the desired bound already holds. Hence the same local version follows with Q and a possibly increased fixed log power, for \(Q\le4\). Throughout the iteration the ambient X and its low count are unchanged. No subcall at another physical order assumes this low-count restriction anew.

## 4. Rates from the trivial starting power

Start with \(q=2\) from [the original representative proof](expander_quotient_support.md#1-the-support-bound) using only the trivial disjoint-path bound and its signed escape inputs. The numerical convention for that step is [the guarded damage comparison](shared_margin_damage.md#1-statement), using actual smaller pieces in the cited two-N proof. The same two girth arguments give the corresponding starting (1) for aggregate intervals. No positive path power has been inserted at this stage. The local version also uses the explicit partition. When an independently established larger starting q is available, keep the better rate.

At fixed \(\theta\) the recurrence
\[
                 q_{j+1}=1+q_j/(2-\theta)
\]
starting at two increases to \((2-\theta)/(1-\theta)\), which tends to \(15/7\) as \(\theta\uparrow1/8\). In particular, for every fixed \(2<Q<15/7\) one obtains
\[
        \boxed{\displaystyle
       \tau_s\lesssim z(1+L_s/s)+n s^{-Q}L_s^A}
\]
at some finite A with the stated input and log conventions. Only finitely many iterations are needed, choosing \(\theta\) first and weakening a slightly better power if necessary. On disjoint guarded tests the same proof yields
\[
             \sum_{\rm failures} d_i
                        \ll z+1+n d^{1-Q}L_d^B .
\]
Consequently for a **single** test every fixed exponent above \(7/15\) suffices in the order term of [the strict terminal interval](cheap_seed.md#1-distance-threshold), by taking a suitable Q, absorbing the log at large n and choosing the coefficient of z large enough. The premise remains \(d\ge C(z+n^a)\), where d is the actual distance. This gives no estimate on how many neighbors a weak side has without a further geometric transfer.

## 5. Extension to every fixed power below five halves

Under the added hypotheses of [the aggregate forest extension](aggregate_intervals.md#6-with-the-simultaneous-tree-count), we may instead use any fixed \(0<\theta<1/3\) and iterate through \(q\le5/2\). Sections 1–3 are unchanged, since the only additional cost in §2 is a fixed number of colors independent of the generator threshold. Here
\[
                         \frac{2-\theta}{1-\theta}
                            \ \longrightarrow\ \frac52 .
\]
Thus conclusions (1) and §4 hold for **every fixed \(2<Q<5/2\)**, starting from the trivial path estimate with its stated independent signed and finite dependencies. The single-test threshold can now be \(d\ge C_a(z+n^a)\) for **any fixed \(a>2/5\)**. The local rank statement holds if \(z\le\sqrt n\), the global-log statements do not require this. No step uses a comparison of the unknown finite N to an input-dependent lower bound on n. The paid orders in the underlying tests either have direct strict comparisons or are among the explicitly discarded large orders.
