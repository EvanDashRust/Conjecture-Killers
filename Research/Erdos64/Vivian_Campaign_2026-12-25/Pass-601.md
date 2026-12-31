# Pass 601 — Restore the true cut labels in a logical expander

31 December 2026 UTC. **A conditional arbitrary-degree logical-to-physical transfer and a quantitative expensive-slot obstruction.** We prove an expansion estimate based on actual vertex boundary, not sums of physical prices or a degree cap. Crucially, when a small logical cut is removed during the proof, we put back every *real* cut label that has a surviving incident slot, retaining its true edges. We never collapse those labels to an artificial center. This gives a lower bound on how many different anchors in a large expanding logical region must be incident to slots of large physical order, or to slots of logarithmically large terminal price. The unbounded-price case remains open.

## 1. Collaborator input and scope

Mabel's [relative physical damage theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/0501eea55a8b1740fc95b012bed7c7fe85107dca/Research/Erdos64/work/astra63/relative_expander_damage.md) gives the physical input (RE): for a sufficiently large simple dyadic-free graph X of order \(m\le N\), vertex expansion at least \(\xi\ge m^{-\gamma}\), \(\gamma=1/1000\), requires more than \(c_0\xi m\) sites of degree below three, \(c_0=10^{-5}\). Here N is the one-defect minimum, not the least unrestricted minimum. We use this same written input as [Pass 599](Pass-599.md). It is not an independently certified finite threshold.

Her [weighted core trimming](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/weighted_core_cut.md) and [bare large block](https://github.com/EvanDashRust/Conjecture-Killers/blob/9882e8c4e2de7af17fb448b0a9a4ea718db4ea1e/Research/Erdos64/work/astra63/bare_expander_core.md) concern ordinary menu networks with logical expansion, and leave potentially very costly slots incident to lost anchors or confined to small single-joint sides. The new transfer below does not require an upper bound on the number of occupied price ranges. It isolates when those losses can be put back into a real physical expander. It is useful only when enough potentially large-volume slots can be paid by a small number of endpoints.

At [44109572](https://github.com/EvanDashRust/Conjecture-Killers/commit/4410957299ad6c30a70f25bc9f0282667b159cac), [Restart 45](https://github.com/EvanDashRust/Conjecture-Killers/blob/4410957299ad6c30a70f25bc9f0282667b159cac/Research/Erdos64/work/astra63/ViseRestart45.md) records the new [radius-three theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4410957299ad6c30a70f25bc9f0282667b159cac/Research/Erdos64/work/astra63/radius_three.md): every connected graph with at least two sites, all at distance at most three from a center and all except possibly the center full, contains \(C_4,C_8\) or \(C_{16}\). Its trace is checked in two implementations, including 22,590 surviving states and 6,641 leaves. The transfer bounds the order of a dyadic-free graph by a constant times the count of designated low-site labels plus sites farther than three from those labels. We review and use that transfer only as a further optional corollary in §6; no independent full certificate replay is claimed in this pass. It is an order-independent result, and its finite proof must not be confused with the minimum-order scope of RE.

Mabel's [rank-two transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/4410957299ad6c30a70f25bc9f0282667b159cac/Research/Erdos64/work/astra63/rank_two_transfer.md) also extends the finite Cayley theorem for certain generating triples or two inverse pairs when the commutator has a normal nilpotent subgroup with elementary abelian quotient of rank at least two over a prime at least 31. This is a restricted group-theoretic theorem, not a new absolute length or order ceiling. Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4 remain unchanged.

## 2. Expansion through private physical slots

Let H be a finite simple logical graph on distinct actual anchors, with vertex expansion at least \(0<\beta\le1\) for sets of size at most half. Its actual physical expansion X consists of those anchors and private two-terminal slots on its edges. A bare slot is one edge. For each nonbare slot require:

* every open connected component after removing its two poles sees both poles (this follows if every open vertex lies on a physical through path);
* interiors of distinct slots are disjoint, no contacts with the rest of X except their own two poles;
* at most \(B\) interior sites per slot.

All edges belong to the specified slots. There are no virtual markers or extra abstract joins. No degree condition is needed for this expansion lemma. Suppose for every set A of anchors
\[
              \sum_{e\text{ with both ends in }A}|V(e)^\circ|
                                     \le\Lambda |A|.           \tag{1}
\]
Define \(D=1+B+\Lambda\). Then the **physical** graph X has vertex expansion at least
\[
                              \boxed{\beta/(8D)}.             \tag{2}
\]
In particular if each logical induced subgraph has at most \(\kappa |A|\) edges we may use \(\Lambda=\kappa B\), with no maximum-degree hypothesis. A small logical degree average globally alone would not suffice for (1); we need the hereditary induced-set inequality.

### Proof by an actual separator

For any nonempty set U of physical vertices of size at most \(|X|/2\), let \(W=N_X(U)-U\), \(w=|W|\), and \(V=X-(U\cup W)\). There are no physical edges from U to V. Mark as bad any slot whose **open interior** meets W; at most w such slots exist by privacy. Form a logical separator K consisting of all anchors in W and the two anchor ends of every bad slot:
\[
                              |K|\le3w.
\]
Let \(A_U\) be the anchors in U off K, and \(A_V\) the anchors in V off K. They partition \(V(H)-K\). There is no logical edge from \(A_U\) to \(A_V\): a through path on such an edge avoids W, which would give an actual connection from U to V without crossing their real separator. No assertion about the external incidences of K is needed.

Every good slot whose open interior meets U has both anchor ends in \(A_U\cup K\). Indeed any connected open component meeting U must be wholly in U since the open part misses W and there are no U-to-V edges. This component sees both of its poles. The same applies to V with \(A_V\cup K\). Bad slots contribute at most Bw open vertices in either count. By (1),
\[
 \begin{aligned}
      |U|&\le (1+\Lambda)(|A_U|+3w)+Bw
                 \le D(|A_U|+4w),\\
      |V|&\le D(|A_V|+4w).
 \end{aligned}
\]
As \(|V|\ge |U|-w\), both logical sides have size at least \(|U|/D-5w\). Expansion of the smaller logical side (if empty, the inequality is automatic) gives \(\beta\min(|A_U|,|A_V|)\le|K|\le3w\). Thus
\[
 \frac{\beta |U|}{D}\le (3+5\beta)w\le8w.
\]
This proves (2). The loss is proportional to the number of private interiors actually hit by W, not to the incidence count of a high-degree anchor. The proof also works for the disconnected-open-part case, for example parallel private through alternatives: each open component used in the count must really contact both poles.

### A usable hereditary bound for ordinary slots

In the application take X dyadic-free of order at most N. Ordinary slots satisfy the genuine [two-port physical decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition), with strictly smaller comparison order for their individual ordinary pieces. Let P bound every actual terminal maximum in the whole retained slot expansion. Each slot has a true path of power length \(2^j\) including 1 and 2. For a bare edge or a direct contact use one; if two terminals have a common neighbor use two. Otherwise identify the two terminals in the slot alone. The merger has degree at least two, all other vertices are full, and the comparison is strictly below N, so the forced dyadic must open into a true power path between different terminals. A same-terminal closing would already have occurred in the original slot. This uses full interior stars and the original strict order; no extra actual site is introduced.

Choose one such power path per slot. At each fixed power, the projection on the anchors is a simple dyadic-free graph, also on every induced anchor subset. Different slots have private open interiors; a projected simple cycle of dyadic length lifts to a physical dyadic since the multiplier is a power of two. At orders smaller than N, each projected graph is 2-degenerate by the one-defect minimum comparison. If its order is exactly N, delete just one vertex for the hereditary count; adding that vertex back costs at most its order minus one, giving at most three times its order in edges. This last estimate avoids applying minimum-order exclusion at equality. Thus with \(r=1+\lfloor\log_2 P\rfloor\) price classes we have
\[
                        |E(H[A])|\le3r|A|
\]
for every A. If an independent power witness is given for each slot, the same bound works without its ordinary decomposition. Consequently \(D=1+B+3rB\) suffices in (2).

## 3. Put real deleted labels back, rather than mark all their neighbors

Let J be a logical graph of order n with vertex expansion at least \(0<\alpha\le1\). Adjoin h new anchor labels Y, \(h\le n/2\), each adjacent to at least one J vertex. Retain arbitrary real J-to-Y edges, no Y-to-Y edges. Then \(H=J\cup Y\) has vertex expansion at least
\[
                         \boxed{1/(6/\alpha+h)}.              \tag{3}
\]
There is no constraint on how many vertices in J a label touches.

In fact, for \(S\subseteq V(H)\) with size at most \((n+h)/2\), put \(R=S\cap V(J)\) and write w for its external neighbor count in H. The graph H is connected, so a nonempty such S has \(w\ge1\). If \(|R|\le n/2\), then \(|R|\le w/\alpha\) (including the trivial empty case). Hence
\[
                           |S|\le (1/\alpha+h)w.
\]
If \(|R|>n/2\), set \(T=V(J)-(R\cup (N_J(R)-R))\). The outside neighbors of T in J are inside \(N_J(R)-R\), by its definition. If T is empty, the whole complement of R is already in that latter boundary. Otherwise expansion gives \(w\ge\alpha|T|\). In both cases
\[
             w\ge\frac{\alpha}{1+\alpha}(n-|R|)
               \ge\frac{\alpha n}{8}
               \ge\frac{\alpha}{6}|S|,
\]
using \(h\le n/2\), \(|R|\le(n+h)/2\). This proves (3).

Combined with (2), a modest number of actual boundary labels with their whole bounded-size incident slots reduces the lower bound to
\[
                         \xi\ge\frac1{8D(6/\alpha+h)}.         \tag{4}
\]
Importantly this is **not** \(h\) multiplied by the degrees of those labels. We retain every original incidence in J, including the slots going to Y, and count at most h possible low anchors in the restored graph. Neither the physical expansion estimate nor the degree count on this larger retained graph uses invented edges or a shared folded apex.

## 4. A necessary number of expensive slot endpoints in an expanding logical region

Here is the concrete comparison consequence. Let G be the actual expansion of a simple logical graph H on n anchors, with private ordinary slots as above, \( |G|\le N\), and dyadic-free. Let E be a marked anchor set containing all low anchors. All unmarked anchors and all open slot sites have their full stars in G. The underlying logical graph has expansion at least \(0<\alpha\le1\) up to half and has **no virtual marker in its edge set**. 

Fix an integer price cap P at least two. Form F by taking E together with **both** endpoints of every slot whose true maximum terminal price is greater than P. Put \(f=|F|\). Suppose every retained (price at most P) slot has at most \(B=B(P)\) physical interior sites, and let
\[
       r=1+\lfloor\log_2 P\rfloor,\qquad D(P)=1+B+3rB.
\]
Then for all sufficiently large n, necessarily
\[
                 \boxed{\, f+1>
                     \frac{\alpha(n/2)^\gamma}{120D(P)}.\,}   \tag{5}
\]
This is a structural lower bound on the number of **different actual marked/expensive endpoints**. It leaves unrestricted prices on the excluded slots and never charges their physical interiors to a logical deletion.

### Proof

Suppose the reverse weak inequality holds. In particular \(f=o(\alpha^2 n)\): since \(f+1\ge1\), we have \(\alpha\ge120D(P)/(n/2)^\gamma\), so \(f/(\alpha^2 n)\le O(n^{2\gamma-1})=o(1)\), uniformly in P and \(\alpha\) in this range. Use the [elementary expansion pruning](https://github.com/EvanDashRust/Conjecture-Killers/blob/9814542bd16f2dc2a2a0089f99ed6e8c9d18a0ae/Research/Erdos64/work/astra63/expander_entrances.md#2-two-elementary-expansion-facts) to omit F and at most \(2f/\alpha\) further anchors, leaving a genuine induced logical J of expansion at least \(\alpha/2\). Put \(K=V(H)-V(J)\), so \(|K|\le3f/\alpha\). The pruning proof's size guard \(O(f/\alpha^2)=o(n)\) is verified, and
\[
                  |K|\le (n/2)^\gamma/(40D(P)),\qquad
                  |J|\ge n/2
\]
for large n. This includes f=0, when no pruning beyond the empty set is required.

Now put back as Y precisely the actual K anchors adjacent to J, and retain **every whole original slot with at least one end in J**. Slots with both ends outside J need not be retained. Every retained slot has maximum at most P since the endpoints of every over-P slot were put in F. No high-price slot has been partially priced or replaced with an abstract edge. The restored physical graph X is a subgraph of G, hence still dyadic-free and at order at most N. All its J anchors retain their entire original stars and all slot interiors are full; the only possible low sites are the h actual retained labels \(Y\subseteq K\). Even a high-degree label is counted once.

By (3) with expansion \(\alpha/2\), and \(h\le3f/\alpha\), the restored logical graph has expansion at least
\[
                  (12/\alpha+h)^{-1}\ge\alpha/[15(f+1)] .
\]
Apply (2) and the power-projection volume bound:
\[
                \xi_*=\alpha/[120D(P)(f+1)]
\]
is a valid physical expansion rate. Denote by \(m=|X|\ge n/2\) its physical order. Our assumed inequality gives \(\xi_*\ge(n/2)^{-\gamma}\ge m^{-\gamma}\). Also
\[
                  h\le(n/2)^\gamma/(40D(P))
                     \le c_0(n/2)^{1-\gamma}
                     \le c_0\xi_*m
\]
for all sufficiently large n, since \(2\gamma<1,\ D(P)\ge1,\ c_0=10^{-5}\). These verify precisely the hypotheses of RE **in X**, not in a folded graph or an unexpanded weighted network. RE contradicts dyadic avoidance, proving (5).

Notice the factor \(\alpha\), not \(\alpha^2\), in (5): the count \(|Y|\) enters the logical expansion estimate as an additive penalty in the reciprocal rate in (3). Merely bounding the number of marked *neighbors* of K would not give this conclusion. There was no such bound.

## 5. Explicit consequences for price and physical volume

There is an explicit ordinary slot volume cap available. By [Pass 467 §1](Pass-467.md#1-physical-order-directly-from-physical-circumference), an ordinary raw two-port body strictly below N of true terminal maximum p has physical circumference at most \(2p\) and order at most \(2\cdot3^{2p}\), using the stated treedepth theorem and the physical component peeling argument. A complete ordinary slot is a serial list of such bodies with genuine bridges and/or shared joins. Its maximum is the sum of the raw maxima plus a nonnegative number of unit edges. If this sum is at most P, the sum of the raw orders is at most \(2\cdot3^{2P}\) (each raw factor is at least two, and the product bounds their sum). Any extra serial vertices are at most \(P+2\), overcounting both anchors. Thus a uniform safe cap on its open order is
\[
                              B(P)=3^{2P+1}\quad(P\ge2).
\]
In particular \(D(P)=O(3^{2P}(1+\log P))\). This uses the earlier body-order theorem only for ordinary raw pieces, not for an arbitrary path-weighted slot lacking those physical hypotheses.

If the logical expansion is at least \(n^{-o(1)}\) and the marked-anchor count is at most \(n^{\gamma/3}\), choose
\[
                        P=\left\lfloor
                            \frac{\gamma\log n}{8\log3}\right\rfloor .
\]
For sufficiently large n this is at least two, and \(D(P)=n^{\gamma/4+o(1)}\). Equation (5) then forces at least \(n^{\gamma/2}\) **distinct actual anchors incident with slots of terminal maximum exceeding P**. Each such slot has a real logarithmically long through passage. This is an endpoint abundance, stronger than the assertion that at least one expensive slot exists. It excludes hiding *both* ends of all such escapes within a subpolynomial-sized logical cut. It does not exclude many expensive slots sharing one high-degree endpoint.

There is also a purely **volume-based** statement not needing the order cap from Pass 467. Put in F both ends of every slot having more than a given B open physical vertices. A retained slot has every path at most \(B+1\) edges and a genuine power path by the same strict one-defect comparison. Use
\[
                   r=1+\lfloor\log_2(B+1)\rfloor,\qquad
                   D_B=1+B+3rB .
\]
Run the proof of (5) unchanged with \(D_B\). For \(B=\lfloor n^{\gamma/4}\rfloor\), \(\alpha=n^{-o(1)}\) and at most \(n^{\gamma/3}\) marked anchors, this gives at least \(n^{\gamma/2}\) different anchors incident to slots each containing more than \(n^{\gamma/4}\) actual private interior sites (up to integer rounding of the threshold). Therefore at least half that many separate huge slots occur, since an edge has two ends. This weak polynomial abundance is a genuine physical-volume obstruction, not an order inferred from a large numerical weight.

For the earlier weighted-core result, if its logical cut plus all omitted marks is subpolynomial in n, e.g. in its polylogarithmic \(t\) regime, then these numerous endpoints persist outside that cut. In a contradiction scenario they must be at small single-joint sides of the remaining bare block or at actual attachments to the omitted labels. A price theorem bounding only edges *on* the large block would not exclude this escape. Conversely if all slots incident to a surviving anchor had the stated cheap maximum and the removed anchor count met (5), the core's expansion would now yield a genuine dyadic without folding a high-degree hub or inventing a path.

### A balanced separator when prices grow very slowly

The same transfer gives a conditional logical separator estimate in the range with **no** over-cap slots. For any induced logical subset of order m, mark its original exposed anchors and all missing incident slots' bases (count sites, not incidences), with count b. Retain all actual internal whole slots; unmarked original stars are full in the retained physical graph. If the induced logical graph had expansion \(\beta\ge8D(P)m^{-\gamma}\) and \(b\le c_0\beta m/(8D(P))\), then (2) and RE would contradict dyadic avoidance. Therefore the peeling argument of [Pass 599 §2](Pass-599.md#2-balanced-physical-separator-from-relative-deficit) applies directly to the logical vertices, with rate threshold \(\max(8D(P)m^{-\gamma},8D(P)b/(c_0m))\). The resulting balanced logical separator has size
\[
            O\!\left(\exp(O(D(P)))(b+n^{1-\gamma})\right).
\]
The case when the selected rate is above one is paid exactly as in that peeling proof, by returning all anchors; no physical slot is split. For example if \(P=o(\log\log n)\) then \(D(P)=(\log n)^{o(1)}\), and this bound is \(n^{1-\gamma+o(1)}\) when the initial marked count is at most \(n^{1-\gamma}\). It is weaker than earlier fixed-slot 3-connected theorems in their fixed-cap scope, but this variable-cap separator does not assume the logical graph itself is an unweighted physical comparison. No bound on the degrees of its anchors is used.

## 6. Corollary from the radius-three theorem: a far-interior escape

Mabel's [radius-three boundary transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/4410957299ad6c30a70f25bc9f0282667b159cac/Research/Erdos64/work/astra63/radius_three.md#2-many-centers-and-actual-labels) gives a fixed \(C_3\) such that a dyadic-free physical graph with all low sites in H has order at most \(C_3(|H|+|R|)\), where R consists of the sites at distance greater than three from H. For any proper ordinary slot, take H to be its two actual poles. All open vertices are full there. Write \(R_e\) for the number of its interior sites whose distance to **both** poles within the slot exceeds three. We have
\[
                          |V(e)|\le C_3(2+R_e).
\]
This optional use retains the finite radius theorem's assumptions and does not assert a radius bound from a logical path price.

Choose \(R_0=\lfloor n^{\gamma/4}\rfloor\) and put in F both endpoints of slots with \(R_e>R_0\). Every remaining slot has volume at most \(B=\lceil C_3(2+R_0)\rceil\); apply the volume version of (5). Under \(\alpha=n^{-o(1)}\) and at most \(n^{\gamma/3}\) bad anchors, it forces at least \(n^{\gamma/2}\) distinct anchors incident to slots each containing more than \(R_0\) actual interior vertices farther than three from their own ends. This distinguishes a true far-interior mass escape from merely attaching many short components to a few high-degree cut labels. The cutoff C3 is huge but fixed, so it changes constants, not the asymptotic powers. This is likewise conditional on the stated earlier finite radius and physical-expander inputs.

## 7. Independent checks and status

[Check-601.js](Check-601.js) and [receipt](Check-601.txt) independently test the expansion-transfer bookkeeping. I generated 1,600 logical extensions with real added labels, checked their exact small-graph vertex-expansion constants and 96,000 cuts. I generated another 1,600 physical slot networks with 13,569 true slots (2,755 with disconnected open interiors each contacting both ends) and 37,695 actual physical sites. On 352,000 physical cuts the anchor separation, bad-slot payment, U/V size inequalities and expansion lower bound all held; the cases included 337,902 cuts with an empty logical side off the marked anchor set. A further 4,972 symbolic-log arithmetic controls verify the pruning, label, expansion and degree-loss inequalities used in (5). These synthetic networks need not be dyadic-free; the controls test the graph-theoretic transfer using their actual logical edge-density bounds, not the universal one-defect minimum order claim. No collaborator executable code was run and no new Lean certification is asserted.

The key remaining obstacle is the range of genuinely long slots. The new result requires either many large-price endpoints or many far, physically large interiors in any moderate logical expander; it does not give a cap on those tails. In particular, the earlier bare-block reduction is not a proof that all such incident slots are cheap. Next try to use the old signed-price margin on the actual private high-volume attachments (and the power path cleaning at their real labels) to exclude these required large banks. The unrestricted minimum-order ceiling and theorem remain **open**.
