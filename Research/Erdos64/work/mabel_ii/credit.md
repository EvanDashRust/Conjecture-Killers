# Width credit and disjoint access to the remaining failures

1 January 2027 UTC. This is an inverse statement at the **original opening**, not at an unspecified descendant. It uses [the single-count argument](one_count.md). In particular it does not require a degree bound, an upper order comparison or a numerical terminal qualification. The aperture and linkage constants are not evaluated.

## 1. A sufficient test with sparse access

Take the actual setting of [one count §1](one_count.md#1-theorem). Fix \(c,J,\delta>0,\ J\ge1\). Take a real simple cycle C of at least \(cM\) logical steps, writing \(m_0=|E(C)|\). For each real whole slot f denote its price set by \(A_f\), its true maximum by p, its maximum consecutive width by w and its largest internal logical circumference by L (using three as a floor). Use the same fixed alternatives as there, including the exact guarded intervals if desired. Let \(0<\lambda\le1\), \(A\ge1\) be **arbitrary fixed constants**. There is a number \(\sigma_0>0\) depending just on \(c,J,\delta\) and the fixed comparison data, **independent of A and \(\lambda\)**. There are \(H,\epsilon>0\) and a finite M ceiling, which can depend on all the parameters, for this test.

Declare a nonfixed slot acceptable if \(p\ge H\) and, for some integer \(b\in[\lambda p,p]\),
\[
                        |A_f\cap[1,b]|\ge b/2-A w-\epsilon p.       \tag{1}
\]
Let Y be the endpoints of the remaining nonfixed slots. Require at most \(\sigma_0 m_0\) vertex-disjoint paths in the opening from C to Y, with endpoints counted and trivial paths allowed. There is no restriction on incidences at Y, or on its total size. Then M is bounded.

### Justifying the width credit

On a denial sequence, the only new numerical case in [the single-count proof](one_count.md) concerns slots beyond the growing threshold. Choose its rank allowance \(K\to\infty\) slowly enough also to have **all internal gaps at most \(p/K^2\)** there. This follows uniformly from [vanishing gaps](../astra63/vanishing_gaps.md), or by changing one raw term at a time for a serial list, with bounded term gaps harmless. The loss other than Aw is required at most \(p/K^2\), by the same slow choice. Having reverted to the ambient original price parameters for the initial supermacroscopic case, the actual comparison and physical paths in [one count §§2–3](one_count.md#2-a-support-and-the-short-paths-that-it-would-need) use only genuine choices.

In the short list let f be the selected dominant slot and let v be the additional price paid on its arm. We have \(d_f+v=O(p/K)\) for a constant fixed before the label tests. A reserved stem used along with it also has minimum \(O(p/K)\), since the mate is chosen with no larger maximum or in a no higher band as there. Separate the following two types **after** selecting f.

* If \(w\le C_*p/K\), the loss in (1) is \(O_{A,C_*}(p/K)\). This is exactly the order used in [the local estimate](one_count.md#4-a-summable-local-estimate-above-w). In the simultaneous lower-scale test it is \(o(p)\) as required. The cost \(p/K^2\) in the setup of that proof is more than sufficient. No use of a smaller tolerance is made after the offset \(O(p/K)\) is included.
* Otherwise take \(C_*\) sufficiently large so the total minimum and extra cost, also with a possible stem, is at most \(w/100\). Two such arms with widths in \([D,2D)\) cannot have position gap at most \(D/4\) on one rail at a common label or on a monotone row in summed physical coordinates. Indeed, for maxima \(p_1\le p_2\), add a longest interval of the first to the whole second menu. If the second's gap is at most that interval's width, this has excess at least \(2w_1-p_1+p_2-2d_2\). It is also possible to use the other order. **Both** gaps here are at most \(2D/(C_*K)\), so either order works and the costs fit. A shared stem is omitted at a tied anchor, as always. Thus in an interval of length l these positions number \(O(1+l/D)\).

For the second type in the low-range proof, summed widths are not needed. At each one-label or ordered test with \(p=O(l)\), sum the spacing estimate over dyadic D between the diverging minimum width and \(O(l)\), getting \(o(l)\). The remaining physical tests have small minima, linear cardinality and unit changes as in [one count §3](one_count.md#3-at-or-below-the-average-rail-length). In the high-range proof \(W=\lfloor P/K\rfloor\), at band s above W all width classes have \(D\gtrsim s/K\). Thus the required one-label or ordered count is \(O(1+\log(2K)+WK/s)\) on each bin pair, by summing through \(2s\). This costs \(O((1+\log(2K))^2+K)=o(W)\) summed over those s. Apply the same inversion and guard argument, whose factor depends only on (2) of that proof. Thus [(5) there](one_count.md#4-a-summable-local-estimate-above-w) is preserved. When separating types, choose mates within the type before testing its list, as allowed by the label budget. This proves the width change.

If using a fixed donor interval, restrict it to its actual interval for the short-arm calculation as in [all prices §6](all_prices.md#6-what-the-result-replaces). Its restricted maximum has the fixed positive margin needed there. It retains true physical minima in the support bill and the original whole prices in the exterior donor tests. For the early high cap test every selected f is itself a genuine unrestricted edge.

### Replacing exceptional sites by a linkage

Instead of deleting all edges at Y, take a minimum vertex cut D from the available sites of C to Y, allowing endpoint deletion. Keep the components of \(X-D\) meeting the remaining C sites and restore all their incidences to D. Mark the retained cut vertices and the marker ends. No failed price test is used, because a failed edge would have an endpoint in a surviving component. Every unmarked vertex has its original stars. At most \(|D|\) C sites are missing. In the [initial system](one_count.md#2-a-support-and-the-short-paths-that-it-would-need) keep C in the original graph, using just this restricted domain U for new paths. Clipping on C pays for any surviving F edges as before. Take \(\sigma_0\) smaller than half the mark allowance \(\sigma\) in [all prices §3](all_prices.md#3-a-largest-admissible-support); it uses only the fixed price bound and marked comparison. Every growth step pays the whole old support at once. This proves §1, since small cut rank is the only use of the original exceptional-site budget. The same change works for the [low nominal ceiling](low_windows.md) under its own parameters.

## 2. Consequence without any menu hypothesis

In any proposed growing sequence of ordinary derivations at the stated opening, fix the fixed-price data. Fix \(\lambda>0\) and any \(A\ge1\). For sufficiently large M, from **each** actual C as above there must be more than \(\sigma_0 m_0\) disjoint paths to endpoints of nonfixed slots with at least one of the following properties, for constants H and \(\epsilon\) depending on the data:

1. \(J<p<H\).
2. \(p\ge H\) and for **every** \(\lambda p\le b\le p\),
   \[
              b/2-|A_f\cap[1,b]|>A w+\epsilon p.               \tag{2}
   \]

The fixed three-neighbor input and the constants did not depend on the chosen C. Thus this assertion applies even to a varying choice of C. It is a disjoint linkage to real endpoints. It does not assert simultaneous traversal of the corresponding slots by a cycle, or disjointness of the other ends of these slots.

Let \(C_1\ge1\) be the constant of [signed half](signed_half.md#1-statement). Since \(E^+\le w\), (2) at \(b=p\) gives
\[
                      C_1 L>(A-C_1)w+\epsilon p.                \tag{3}
\]
Taking A sufficiently large therefore forces L comparable to p, and the ratio \(w/L\) below any **previously specified** tolerance. The lower bound on \(L/p\) can depend on that tolerance. In particular one may include a test \(L\le \epsilon' p\) as a further fixed alternative at the large prices, for sufficiently small \(\epsilon'>0\) and after first taking \(A>C_1\). The exterior cost of the width does not appear as a negative charge on other edges.

## 3. A finite-band or descending alternative

For fixed \(c,J,\delta\) and any sequence of these circuits, either on a subsequence a fixed finite band \(J<p<H'\) of nonfixed edges has access rank at least \(\sigma_0 m_0/2\), or one can arrange \(\Omega(M)\) vertex-disjoint accesses to distinct nonfixed edges with
\[
     p\longrightarrow\infty,\qquad L\longrightarrow\infty,
            \qquad w=o(L),\qquad
      \frac{\displaystyle\inf_{\lambda p\le b\le p}
                   (b/2-|A_f\cap[1,b]|)}{1+w}\longrightarrow\infty
                     \quad\text{for each fixed } \lambda>0 .    \tag{4}
\]
In the second case choose \(A\to\infty,\ \lambda\downarrow0\) sufficiently slowly in §§1–2, increasing each required H to force \(\epsilon p\to\infty\) and \(\epsilon p/C_1\to\infty\). At each fixed choice we are in the branch where deleting the low-band paths costs at most \(\sigma_0 m_0/2\). Every retained endpoint has an incident second-type slot. At most two endpoints can select the same edge, so choose one per different edge. The width of a nonbare slot is at least one. Apply (3). The number of choices at each fixed stage need not be uniform in any parameter except the original fraction of the circuit retained.

For each retained slot take a real constituent raw whose derivation realizes L. Every price in its terminal menu can be translated into the whole slot, so its width is at most w. This yields **linearly many separate raw width failures**, each at its own internal circumference. The slot interiors are disjoint even though the slots might share a contact. No terminal qualification of the original maximizing opening was used. In particular, if all such immediate slots have \(w\ge a_0L\) at some fixed \(a_0>0\), then a failure necessarily has high disjoint access in a fixed finite price band **at that same opening**. The analogous [hereditary finite-band result](bounded_band.md) allowed a different opening lower in the derivation.

There is no simultaneous fixed fractional lower bound on every deficit in (4) when A varies. Statements (2)–(3) give that fractional conclusion with previously fixed tests. The remaining finite band in §3 has not been excluded.
