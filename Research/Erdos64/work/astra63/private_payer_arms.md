# Simultaneous private arms at many high sites

31 December 2026 UTC. [Vivian 663 §§5–6](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e5200e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-663.md) asks about collisions between the neighbors of different high sites in the same [concentrated region](concentrated_excess.md). The loss below is linear in the number of high sites. The argument retains full stars simultaneously and gives disjoint continuations two steps beyond their first tips. It uses no upper bound on the degrees of those tips.

## 1. Physical hypotheses and conclusion

Let B be a finite simple dyadic-free graph of minimum degree at least two, with b bivalent vertices. Let X be an independent set of h vertices, with every neighbor of X of degree at most three. Put \(t=\sum_{x\in X}d_B(x)\). Assume B has order at most the least order of a minimum-degree-three counterexample, allowing infinity. There is no auxiliary rounded minimality assumption.

There is a collection of records each consisting of

* a site \(x\in X\), a neighbor u of x and the two other neighbors w and a of u,
* a simple four-edge path \(x,u,w,y,z\),

such that \(u,w,a\) all have degree at least three in B, w has no neighbor in X, and every listed vertex other than x lies outside X. The record uses the entire B star of u. We permit a to be y or z. The sets \(\{u,w,a,y,z\}\) of **different records are disjoint**. The roots x can repeat. One can obtain at least
\[
                              (t-26h-2b)/30                     \tag{1}
\]
records. One may replace each coefficient 2 in the linear projection bounds below by an absolute hereditary density bound if there is no order comparison, at the cost of different constants on h and in the denominator. We spell out the change in §5.

The part of the proof preceding the length-four extraction also gives at least \(t-24h-2b\) distinct candidate centers carrying the indicated three neighbors and degrees. Among these centers the edges form a matching plus isolated sites. At least half therefore have mutually private whole stars off X before choosing continuations.

## 2. The projection and first cleaning

For any set S of sites and a power \(p\ge2\), a family of p-edge paths with distinct ends in S and pairwise disjoint open interiors avoiding S has size at most \(2|S|\). The two ends of each path must differ but can occur on other members. Indeed the simple projection on S has no parallel edges by the \(2p\) cycle, and a dyadic would lift at multiplier p. A nonempty family makes \(|S|<|B|\), so the projection is 2-degenerate by the order assumption. In particular at most \(2|S|\) outside sites see S at least twice, choosing just one pair at each.

Let \(T=N_B(X)\). At most \(4h\) **incidences** from X end at sites with two or more X neighbors, by [weighted capacity](linear_pocket.md#weighted-incidence-theorem) applied to X and T. Indeed \(m_2+2m_3\le2h-2\) when \(h>0\), and \(2m_2+3m_3\le2(m_2+2m_3)\). The hypotheses of that calculation hold since no smaller unrestricted example exists below the order of B. Its conclusion is also obtained with \(6h\) in place of \(4h\) by just the two-step projection above, an option independent of weighted capacity.

Take a maximal family of four-edge X-to-X paths as in the projection, and let Z consist of their open sites. Then \(|Z|\le6h\). Every site outside \(X\cup Z\) has **at most one** neighbor in \(T-Z\). Indeed two such neighbors, with one chosen X incidence each, make a forbidden square if their X ends agree and an additional disjoint four-edge path otherwise. The full interior of this last path misses \(X\cup Z\).

Keep the T sites with exactly one X neighbor. Discard sites of Z and those touching Z. Apart from the sites of Z itself, this last cost is at most \(2(h+|Z|)\): choose the length-two passage from the X neighbor to Z through each such site. These passages project on \(X\cup Z\). Thus at least
\[
                    t-4h-|Z|-2(h+|Z|)\ge t-24h
\]
different sites remain. Drop those which are bivalent and those with a bivalent neighbor outside X. This costs at most \(2b\): each low neighbor tested in the second count lies outside \(X\cup Z\) and so is next to at most one remaining site.

Call the survivor set C. Its sites u are cubic. Their two other neighbors are full in B and outside \(X\cup Z\). At most one is in T, by the four-step test at u. Choose one outside T as w and write a for the other. This proves the assertions on the candidates. In particular all the chosen pairs \(\{u,w\}\) are disjoint: the w sites each see just one candidate and are outside T. Among all triples \(\{u,w,a\}\), any site occurs at most twice, once as a center, at most once as a neighbor. An overlap of two triples requires adjacent centers because two distinct centers cannot share one of their off-X neighbors.

## 3. Selecting the four-edge passages

Choose a maximal set of records as in §1 from the indicated centers with these choices of w. Write m for its size. Let W consist of its used sites outside X, so \(|W|\le5m\). Call a candidate untouched if its triple misses W. At most \(2|W|\) candidates are touched.

For each untouched triple try to continue through w. It has at least two other neighbors after u, and none is in X. The number of failures to have even one such neighbor outside W is at most \(2|W|\), by the two-step projection on W through the different w sites.

For each remaining candidate choose such an outside y. Every possible next neighbor of y except u and w must be in \(X\cup W\), by maximality. There is at least one neighbor besides u and w. Otherwise y is bivalent and adjacent to u, excluded in §2. This includes the triangle case \(y=a\), because a was required full. Choose such a neighbor z. It cannot be x, which would close a square.

These new paths \(x,u,w,y,z\) can be projected **together**. Each y lies outside every other chosen pair \(\{u',w'\}\) of the remaining candidates, since otherwise its mate would be an available next site outside \(X\cup W\cup\{u,w\}\). Also no two y's can coincide: the other w would be just such a next site. Thus the open triples \(u,w,y\) are disjoint and miss \(X\cup W\), and all their ends are in \(X\cup W\). We need not preserve a in this projection of failed attempts. The projection at four gives at most \(2(h+|W|)\) paths.

Together,
\[
        t-24h-2b\le |C|
        \le 2|W|+2|W|+2(h+|W|)\le 2h+30m,
\]
proving (1). Only the selected records, rather than the auxiliary failed attempts, are claimed to keep all their star sites private.

## 4. Physical use at either edge-minimized order

Apply this to a bounded B of [concentrated excess](concentrated_excess.md), inside an order-then-size minimum counterexample of minimum degree three or the [one-defect minimum](terminal_comparison.md#exact-reduction). Use the second alternative there and take X to be **all** its internal sites above L. In either host high vertices are independent. The possible lone bivalent at the latter minimum has cubic neighbors. Thus every neighbor of X in B is ambient cubic, and each of the selected centers has its entire genuine ambient star present. Neither w nor a is required cubic in the ambient graph. In particular the other two edges at u are genuine, even when one leads to another high vertex outside X.

With \(\rho=49/100\) and \(f=F(|B|)\), the number of simultaneous records is at least
\[
              \frac{(L-26)h+(2/49)b+(100/49)f}{30}.             \tag{2}
\]

Using the strengthened coefficient \(7/16\) of [Pass 663](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e5200e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-663.md) replaces the final two numerator terms by \(2b/7+16f/7\), conditional on that sharpening. The positive b term in (2) already uses just the original result. The argument applies regardless of how many paying sites occur relative to b. It does not guarantee that most of the stars belong to a single x.

For any chosen records rooted at the same x, the two initial length-four arms prohibit a simple path between their two z sites of any length \(2^j-8>0\) disjoint from the rest of those paths and avoiding x. For **different** roots such a connector gives a real power path between the roots, and a family of such connectors private also relative to the other arms can be counted by projection at each fixed price. To use this, the resulting power paths must have disjoint open interiors off X. No combination of paths which share an interior is licensed. The supply theorem does not itself give the connectors.

## 5. Without the order assumption

Take an absolute \(A\ge2\) bounding the ratio of edges to vertices in all finite simple dyadic-free graphs, using [Liu and Montgomery](https://arxiv.org/abs/2010.15802). Every power projection costs at most A times its order. At most \(3Ah\) incidences reach T vertices with several X neighbors by the two-step test, since each sees at most three. Now \(|Z|\le3Ah\) and losses from touching Z outside it cost \(A(h+|Z|)\). Hence \(|C|\ge t-(7A+3A^2)h-2b\). Section 3 gives \(|C|\le Ah+(2+2A)|W|\). Thus the same conditions on the stars and the projected contacts give
\[
                  m\ge \frac{t-(8A+3A^2)h-2b}{10+10A}.
\]
The [checks](check_private_payer_arms.py) and [receipt](check_private_payer_arms.txt) exercise the cleaning, maximality and projection arguments.

The replay uses the earlier sampled profiles when eligible and small triangle-decorated pairs of arms with actual cycles checked directly. It verifies each selected set and both types of failed extension, including 100 four-edge projections from failed attempts. The tests can have many defects, do not need to meet the concentration threshold, and are not an enumeration or a verification of the existence of either minimum.
